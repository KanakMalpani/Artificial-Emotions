"""Deterministic tests for agent security hardening, bounded I/O, and harness contracts."""

from __future__ import annotations

import io
import json
from pathlib import Path
from typing import Any

import pytest
from pydantic import ValidationError

import artificial_emotions.audit_log as audit_mod
import artificial_emotions.llm as llm_mod
import artificial_emotions.mcp_server as mcp_mod
import artificial_emotions.memory as mem_mod
from artificial_emotions.api_pkg.routers.families import (
    AssessAffectRequest,
    DeepenEmotionRequest,
)
from artificial_emotions.config import clear_config_cache


class _FakeSizedResponse:
    def __init__(self, raw: bytes) -> None:
        self._raw = raw

    def read(self, n: int = -1) -> bytes:
        if n is None or n < 0:
            return self._raw
        return self._raw[:n]

    def __enter__(self) -> _FakeSizedResponse:
        return self

    def __exit__(self, *exc: Any) -> bool:
        return False


def test_llm_rejects_unsafe_urls_embedded_creds_and_spoofed_local(monkeypatch: pytest.MonkeyPatch):
    for var in (
        "LLM_API_KEY",
        "OPENAI_API_KEY",
        "LLM_BASE_URL",
        "OPENAI_BASE_URL",
        "LLM_MODEL",
        "OPENAI_MODEL",
    ):
        monkeypatch.delenv(var, raising=False)

    with pytest.raises(ValueError, match="scheme"):
        llm_mod.resolve_llm_settings(base_url="file:///etc/passwd")

    with pytest.raises(ValueError, match="scheme"):
        llm_mod.LLMClient("k", "m", "file:///etc/passwd")

    with pytest.raises(ValueError, match="credentials"):
        llm_mod.resolve_llm_settings(base_url="https://user:pass@api.example/v1")

    with pytest.raises(ValueError, match="credentials"):
        llm_mod.LLMClient("k", "m", "https://user:pass@api.example/v1")

    # Substring spoofing must NOT treat https://localhost.evil.com/v1 as local.
    assert llm_mod.resolve_llm_settings(base_url="https://localhost.evil.com/v1") is None

    # Whitespace-only keys must fail closed for remote hosts.
    monkeypatch.setenv("LLM_API_KEY", "   ")
    assert llm_mod.resolve_llm_settings(base_url="https://api.example/v1") is None


def test_llm_blocks_oversized_response_and_path_spoofed_openrouter_headers(
    monkeypatch: pytest.MonkeyPatch,
):
    seen_headers: list[dict[str, str]] = []

    def handler(req: Any, timeout: float | None = None) -> _FakeSizedResponse:
        del timeout
        seen_headers.append({k.lower(): v for k, v in req.headers.items()})
        body = json.dumps({"choices": [{"message": {"content": "ok"}}]}).encode("utf-8")
        return _FakeSizedResponse(body)

    monkeypatch.setattr(llm_mod.urllib.request, "urlopen", handler)

    spoofed = llm_mod.LLMClient("k", "m", "https://evil.com/openrouter.ai/v1")
    assert spoofed.chat("s", "u") == "ok"
    assert "http-referer" not in seen_headers[-1]
    assert "x-title" not in seen_headers[-1]

    def oversized_handler(req: Any, timeout: float | None = None) -> _FakeSizedResponse:
        del req, timeout
        return _FakeSizedResponse(b"x" * (llm_mod.MAX_RESPONSE_BYTES + 1))

    monkeypatch.setattr(llm_mod.urllib.request, "urlopen", oversized_handler)
    client = llm_mod.LLMClient("k", "m", "https://api.example/v1")
    with pytest.raises(ValueError, match="maximum allowed size"):
        client.chat("s", "u")


def test_memory_atomic_save_size_cap_and_symlink_guards(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    monkeypatch.delenv(mem_mod.ENV_NO_MEMORY, raising=False)
    mem_path = tmp_path / "memory.json"

    mem = mem_mod.PersistentMemory.load(mem_path)
    mem.record_session(domain="ai", topic="hardening", steps_taken=1)
    assert mem.save() is True
    assert mem_path.is_file()
    leftovers = [p for p in tmp_path.iterdir() if p.suffix == ".tmp"]
    assert leftovers == []

    # Oversized memory file fails closed to empty memory without raising.
    orig_stat = Path.stat

    class _BigStat:
        st_size = mem_mod.MAX_MEMORY_BYTES + 1
        st_mode = 0o100644

    def fake_stat(self: Path, *args: Any, **kwargs: Any) -> Any:
        if self == mem_path:
            return _BigStat()
        return orig_stat(self, *args, **kwargs)

    with monkeypatch.context() as mp:
        mp.setattr(Path, "stat", fake_stat)
        loaded_big = mem_mod.PersistentMemory.load(mem_path)
    assert loaded_big.sessions == []
    assert "exceeds" in capsys.readouterr().err

    # Symlink guards fail closed across load, save, and delete_file.
    orig_is_symlink = Path.is_symlink
    monkeypatch.setattr(
        Path,
        "is_symlink",
        lambda self: True if self == mem_path else orig_is_symlink(self),
    )
    loaded_sym = mem_mod.PersistentMemory.load(mem_path)
    assert loaded_sym.sessions == []
    assert "symlink" in capsys.readouterr().err
    with pytest.raises(OSError, match="symlink"):
        mem.save()
    assert mem.delete_file() is False


def test_audit_log_sanitizes_control_chars_and_rejects_symlinks(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    log_path = tmp_path / "audit.jsonl"
    monkeypatch.setenv("CURIOSITY_AUDIT_LOG", str(log_path))
    clear_config_cache()
    try:
        audit_mod.record_audit(
            channel="http",
            name="GET /v1/domains\x1b[31m\x00\n\r\t",
            status=200,
        )
        raw = log_path.read_text(encoding="utf-8")
        assert "\x1b" not in raw
        assert "\x00" not in raw
        lines = [json.loads(line) for line in raw.splitlines() if line]
        assert len(lines) == 1
        assert "GET /v1/domains [31m" in lines[0]["name"]

        orig_is_symlink = Path.is_symlink
        monkeypatch.setattr(
            Path,
            "is_symlink",
            lambda self: True if self == log_path else orig_is_symlink(self),
        )
        audit_mod.record_audit(channel="mcp", name="spark", status="ok")
        assert len(log_path.read_text(encoding="utf-8").splitlines()) == 1
    finally:
        clear_config_cache()


def test_mcp_server_bounds_control_chars_and_recovery_hints(monkeypatch: pytest.MonkeyPatch):
    # Control characters stripped and oversized output truncated with byte count.
    clean_res = mcp_mod._tool_result("ok\x1b[31m\x00!")
    out_text = clean_res["content"][0]["text"]
    assert "\x1b" not in out_text
    assert "\x00" not in out_text
    assert "[31m" in out_text

    huge = "a" * (mcp_mod.MAX_TOOL_OUTPUT_BYTES + 250)
    trunc_res = mcp_mod._tool_result(huge)
    trunc_text = trunc_res["content"][0]["text"]
    assert "truncated; original_bytes=" in trunc_text
    assert len(trunc_text.encode("utf-8")) <= mcp_mod.MAX_TOOL_OUTPUT_BYTES

    # Actionable recovery hints on Unknown tool and Tool error.
    unknown = mcp_mod.handle_message(
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/call",
            "params": {"name": "no_such_tool", "arguments": {}},
        }
    )
    assert unknown is not None
    assert unknown["result"]["isError"] is True
    assert "tools/list" in unknown["result"]["content"][0]["text"]

    def boom(name: str, arguments: dict[str, Any]) -> Any:
        del name, arguments
        raise RuntimeError("bad\x1b[31m arg")

    monkeypatch.setattr(mcp_mod, "dispatch_tool", boom)
    err = mcp_mod.handle_message(
        {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/call",
            "params": {"name": "spark", "arguments": {}},
        }
    )
    assert err is not None
    err_text = err["result"]["content"][0]["text"]
    assert err["result"]["isError"] is True
    assert "tools/list" in err_text
    assert "\x1b" not in err_text

    # Oversized JSON-RPC line rejected in both process_line and run_stdio.
    huge_line = "x" * (mcp_mod.MAX_LINE_BYTES + 10)
    proc_err = mcp_mod.process_line(huge_line)
    assert proc_err is not None
    assert proc_err["error"]["code"] == mcp_mod.INVALID_REQUEST

    in_buf = io.StringIO(huge_line + "\n")
    out_buf = io.StringIO()
    mcp_mod.run_stdio(stdin=in_buf, stdout=out_buf)
    stdio_resp = json.loads(out_buf.getvalue().splitlines()[0])
    assert stdio_resp["error"]["code"] == mcp_mod.INVALID_REQUEST


def test_families_router_pydantic_input_bounds():
    with pytest.raises(ValidationError):
        DeepenEmotionRequest(target="x" * 2001)

    with pytest.raises(ValidationError):
        DeepenEmotionRequest(operationalization="x" * 2001)

    with pytest.raises(ValidationError):
        AssessAffectRequest(families=["epistemic"] * 13)
