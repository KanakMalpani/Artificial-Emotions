"""Deterministic offline unit tests for ``OpenAlexClient`` (no network)."""

from __future__ import annotations

import email.message
import io
import json
import urllib.error
import urllib.parse
from typing import Any

import pytest

import artificial_emotions.openalex as oa_mod


class _FakeHTTPResponse:
    def __init__(self, payload: dict[str, Any]) -> None:
        self._raw = json.dumps(payload).encode("utf-8")

    def read(self) -> bytes:
        return self._raw

    def __enter__(self) -> _FakeHTTPResponse:
        return self

    def __exit__(self, *exc: Any) -> bool:
        return False


def _http_error(code: int, *, retry_after: str | None = None) -> urllib.error.HTTPError:
    headers = email.message.Message()
    if retry_after is not None:
        headers["Retry-After"] = retry_after
    return urllib.error.HTTPError(
        url="https://api.openalex.org/works",
        code=code,
        msg=f"HTTP {code}",
        hdrs=headers,
        fp=io.BytesIO(b"{}"),
    )


def test_openalex_search_works_reconstructs_abstract_and_grants(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    seen_urls: list[str] = []

    def fake_urlopen(req: Any, timeout: float | None = None) -> _FakeHTTPResponse:
        del timeout
        seen_urls.append(req.full_url)
        return _FakeHTTPResponse(
            {
                "results": [
                    {
                        "id": "https://openalex.org/W1",
                        "title": "Honest Uncertainty Reporting",
                        "publication_year": 2025,
                        "doi": "https://doi.org/10.1000/test",
                        "cited_by_count": 42,
                        "abstract_inverted_index": {
                            "world": [1],
                            "Hello": [0],
                            "from": [2],
                            "OpenAlex": [3],
                        },
                        "grants": [{"funder": "NSF"}],
                    },
                    {
                        "id": "https://openalex.org/W2",
                        "title": None,
                        "publication_year": 2024,
                        "grants": [],
                    },
                    {
                        "id": "https://openalex.org/W3",
                        "title": "No grants list",
                        "grants": "invalid-not-list",
                    },
                ]
            }
        )

    monkeypatch.setattr(oa_mod.urllib.request, "urlopen", fake_urlopen)
    client = oa_mod.OpenAlexClient(mailto="tester@example.org")
    hits = client.search_works("uncertainty calibration", per_page=5)

    assert len(hits) == 3
    assert "mailto=tester%40example.org" in seen_urls[0]
    assert hits[0].title == "Honest Uncertainty Reporting"
    assert hits[0].abstract_snippet == "Hello world from OpenAlex"
    assert hits[0].has_funder is True
    assert hits[0].source == "openalex"
    assert hits[1].title == "Untitled"
    assert hits[1].has_funder is False
    assert hits[2].has_funder is None


def test_openalex_concept_counts_cooccurrence_and_works_count(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    seen_queries: list[dict[str, list[str]]] = []

    def fake_urlopen(req: Any, timeout: float | None = None) -> _FakeHTTPResponse:
        del timeout
        parsed = urllib.parse.urlparse(req.full_url)
        params = urllib.parse.parse_qs(parsed.query)
        seen_queries.append(params)
        if "filter" in params:
            expr = params["filter"][0]
            if " AND " in expr:
                return _FakeHTTPResponse({"meta": {"count": 0}})
            return _FakeHTTPResponse({"meta": {"count": 127}})
        return _FakeHTTPResponse(
            {
                "results": [
                    {
                        "id": "W1",
                        "concepts": [
                            {"display_name": "Fish oil", "score": 0.9},
                            {"display_name": "TooLow", "score": 0.1},
                            {"display_name": " ", "score": 0.8},
                        ],
                    },
                    {
                        "id": "W2",
                        "concepts": [
                            {"display_name": "Fish oil", "score": 0.45},
                            {"display_name": "Raynaud", "score": 0.5},
                        ],
                    },
                ]
            }
        )

    monkeypatch.setattr(oa_mod.urllib.request, "urlopen", fake_urlopen)
    client = oa_mod.OpenAlexClient()

    concepts = client.concept_counts("fish oil", per_page=300, min_score=0.3)
    assert concepts["Fish oil"] == pytest.approx(1.35)
    assert concepts["Raynaud"] == pytest.approx(0.5)
    assert "TooLow" not in concepts
    assert seen_queries[0]["per_page"] == ["200"]

    assert client.cooccurrence_count("Fish oil", "Raynaud disease") == 0
    assert seen_queries[1]["filter"][0] == "title_and_abstract.search:Fish oil AND Raynaud disease"
    assert client.works_count("Fish oil") == 127
    assert seen_queries[2]["filter"][0] == "title_and_abstract.search:Fish oil"


def test_openalex_429_retries_with_retry_after_and_exponential_backoff(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    sleeps: list[float] = []
    monkeypatch.setattr(oa_mod.time, "sleep", sleeps.append)

    calls = {"n": 0}

    def fake_urlopen(req: Any, timeout: float | None = None) -> _FakeHTTPResponse:
        del req, timeout
        calls["n"] += 1
        if calls["n"] == 1:
            raise _http_error(429, retry_after="3")
        if calls["n"] == 2:
            raise _http_error(429, retry_after="not-a-number")
        return _FakeHTTPResponse({"meta": {"count": 7}})

    monkeypatch.setattr(oa_mod.urllib.request, "urlopen", fake_urlopen)
    client = oa_mod.OpenAlexClient(max_retries=3)
    assert client.works_count("test") == 7
    assert sleeps == [3.0, 4.0]


def test_openalex_raises_on_non_429_or_retry_exhaustion(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(oa_mod.time, "sleep", lambda _s: None)

    def raise_500(req: Any, timeout: float | None = None) -> _FakeHTTPResponse:
        del req, timeout
        raise _http_error(500)

    monkeypatch.setattr(oa_mod.urllib.request, "urlopen", raise_500)
    client = oa_mod.OpenAlexClient(max_retries=3)
    with pytest.raises(urllib.error.HTTPError):
        client.works_count("fail500")

    def raise_429(req: Any, timeout: float | None = None) -> _FakeHTTPResponse:
        del req, timeout
        raise _http_error(429, retry_after="1")

    monkeypatch.setattr(oa_mod.urllib.request, "urlopen", raise_429)
    exhausted = oa_mod.OpenAlexClient(max_retries=1)
    with pytest.raises(urllib.error.HTTPError):
        exhausted.works_count("fail429")
