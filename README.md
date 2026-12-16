<div align="center">

<a href="#the-60-second-demo">
  <img src="https://raw.githubusercontent.com/KanakMalpani/Artificial-Emotions/main/docs/media/hero-banner.svg" alt="Artificial Emotions — Every AI tool races to answer. This one refuses." width="100%" />
</a>

<br/><br/>

[![CI](https://github.com/KanakMalpani/Artificial-Emotions/actions/workflows/ci.yml/badge.svg)](https://github.com/KanakMalpani/Artificial-Emotions/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-1.1.0-6d28d9.svg?style=flat-square)](docs/ROADMAP.md)
[![Tests](https://img.shields.io/badge/tests-1433%20passing-10b981.svg?style=flat-square)](tests/)
[![Coverage](https://img.shields.io/badge/coverage-91%25-10b981.svg?style=flat-square)](pyproject.toml)
[![Python](https://img.shields.io/badge/python-3.11%20|%203.12%20|%203.13-3b82f6.svg?style=flat-square)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-64748b.svg?style=flat-square)](LICENSE)
[![Offline first](https://img.shields.io/badge/offline-no%20API%20key%20needed-8A2BE2.svg?style=flat-square)](#the-60-second-demo)

<br/>

[**Quickstart**](#the-60-second-demo) · [**60-Emotion Layer**](#-the-6-family-emotional-layer-60-deepened-emotions) · [**Discover**](#-it-generates-questions-nobody-wrote--and-can-show-the-method-works) · [**Curiosity Loop**](#-the-loop-curiosity-with-causes-and-consequences) · [**9 Stances**](#-curiosity-is-not-the-only-useful-feeling) · [**Decompose**](#-going-deeper-decompose) · [**Surfaces**](#-use-it-from-anywhere) · [**Docs**](docs/INDEX.md)

</div>

---

## Why this exists

We have built extraordinary machines for **answering questions**.

We have built almost nothing for **choosing which question deserves the next decade of a career, a grant, or a lab.** That choice is still left to intuition, prestige, and whatever happens to be trending — and it is the highest-leverage decision in all of research.

**Artificial Emotions** is a deterministic **curiosity & computational-affect layer**. Give it a domain, a topic, and an explicit `ValueProfile` of what you care about; get back ranked *unknowns* with gap evidence, credal uncertainty bounds, falsifiable decompositions, and typed affective signals that govern search behavior — without pretending to know answers it has not verified.

> [!IMPORTANT]
> **It will not answer your questions.** That isn't a limitation we're working around — it's the core design boundary. A tool that ranked unknowns *and* invented answers for them would quietly become the overconfident oracle it was built to protect you from.

<table>
<tr>
<td width="25%" valign="top">

### 🎯 Rank
Scores unknowns across six axes under an explicit **`ValueProfile`**. There is no "neutral" mode, because there is no value-free ranking.

</td>
<td width="25%" valign="top">

### 🔬 Decompose
Breaks one unknown into **measurement, baseline, mechanism, confound, and boundary** probes — strictly `assertion_free`.

</td>
<td width="25%" valign="top">

### 🧠 60-Emotion Layer
Runs **6 family engines** through credal UQ, Schmitt hysteresis, preference conflict algebra, and anti-manipulation audits.

</td>
<td width="25%" valign="top">

### 🕰️ Continuity
Tracks disclosed scars, avoidance patterns, and quarantined imagination across CLI sessions — zero silent weight drift.

</td>
</tr>
</table>

---

## The 60-second demo

```bash
git clone https://github.com/KanakMalpani/Artificial-Emotions.git
cd Artificial-Emotions
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

```bash
emotions spark --domain ai --n 5 --compact --json
```

**No API key. No network. No LLM.** Curated seeds and heuristic scoring, entirely on your machine. Live compact output of rank 1 (`compact_unknown`) — not the full inject pack. For a short inject to paste into any model, omit `--json`: `emotions spark --domain ai --n 5`.

```jsonc
{
  "rank": 1,
  "question": "Which training interventions most increase honest uncertainty reporting under incentive pressure to appear confident?",
  "curiosity_score": 0.8648,
  "score_band":      [0.578, 1.151],   // evidence envelope, NOT a confidence interval
  "confidence":      0.242,            // low — and it says so
  "gap_status":      "unknown_with_caveat",
  "axes": { "impact": 0.40, "neglectedness": 1.00, "tractability": 0.70,
            "surprise": 0.30, "answerability": 0.78, "risk": 0.15,
            "cost_proxy": 0.45 },
  "flags": ["heuristic_scoring", "no_literature"],
  "epistemic_cues": {
    "tags": ["information_gap", "curiosity_target", "confusion_risk", "boredom_guard"],
    "primary": "information_gap",
    "honesty": "annotation_only"
  }
}
```

Look at what it volunteered about itself before you even asked: **confidence `0.242`**, flagged `heuristic_scoring`, flagged `no_literature`, and hedged status `unknown_with_caveat`.

---

## 🧠 The 6-Family Emotional Layer (60 Deepened Emotions)

Most "AI emotion" code is cosmetic prompt seasoning. Here, affect is a **deterministic 4-stage typed architecture** (`computational_affect`) spanning **60 individualized emotions across 6 specialized engines** — every emotion owns a distinct appraisal trigger, unique action operator, stance or pipeline role, 3-tier coping ladder, and deepener probe tree.

<div align="center">
  <img src="https://raw.githubusercontent.com/KanakMalpani/Artificial-Emotions/main/docs/media/architecture-constellation.svg" alt="Six-family affective architecture and 4-stage deterministic pipeline" width="100%" />
</div>

### Six specialized engines, zero filler

| Family | Count | Core Appraisals & Guardrails | Representative Emotions |
|---|---:|---|---|
| **Epistemic** | `22` | Gap openness, contradiction density, credal epistemic uncertainty, repeat-ground saturation | `curiosity`, `confusion`, `doubt`, `skepticism`, `humility`, `hubris`, `insight`, `boredom` |
| **Basic** | `9` | CVaR-90 tail risk, taint/dual-use quarantine, Walley IDM credal ABI trust (`s = 2.0`), upside gating | `fear`, `disgust`, `anger`, `sadness`, `joy`, `trust`, `anticipation`, `serenity`, `vigilance` |
| **Social** | `9` | W3C PROV-O lineage integrity, Sybil / self-loop / duplicate rejection, skew & credit attribution | `respect`, `gratitude`, `compassion`, `envy`, `admiration`, `contempt`, `pride`, `shame`, `embarrassment` |
| **Achievement** | `8` | Verified checks vs. unverified claims, effort attribution, plateau detection, bounded mitigation | `triumph`, `disappointment`, `relief`, `regret`, `satisfaction`, `frustration`, `contentment`, `exhaustion` |
| **Volitional** | `7` | Step reversibility classes, deadline decay slope, activation friction, marginal gain & commitment | `determination`, `courage`, `grit`, `persistence`, `caution`, `patience`, `urgency` |
| **Aesthetic** | `5` | Minimum Description Length (MDL) compression gain, cross-domain symmetry, structural discord | `elegance`, `parsimony`, `unity`, `awe`, `dissonance` |

### Four deterministic guarantees built into the layer

1. **Empty frames stay silent & evidence-shrunk:** Supplying an empty `AffectiveInput()` never fabricates emotions. Unverified track records (`verified + failed == 0`) hold `abi_trust` below `0.6`, blocking `ALLOW_BOUNDED` delegation; empty or self-looping `provenance_edges` flag `invalid_provenance_edges` and deny social trust.
2. **Hysteresis & zero-lag safety fast-attack:** `AffectiveDynamicsEngine` uses Schmitt latching (`enter = 0.35`, `exit = 0.20`), novelty habituation (`0.5x` decay floored at `0.125`), and stall detection (`confusion_stall`, `perplexity_stall`, `frustration_stall`, `urgency_fatigue`). Tier-1 safety emotions bypass refractory cooldowns immediately.
3. **Preference-based conflict algebra & 16 grounded synergies:** Safety-monotonic directives (`contain_blast_radius`, `quarantine_taint_or_dual_use`, `halt_irreversible_pending_review`) strictly defeat high excitement or speed — while co-active opposing feelings preserve live ambivalence across **13 opposition axes**.
4. **Anti-manipulation & prompt-boundary safety audit:** Detects coerced urgency, false scarcity, sycophancy on failed outcomes, zero-width (`\u200b`) obfuscation attempts, and injection delimiters before rendering escaped host directives.

### Inspect & deepen any of the 60 emotions

Every single emotion has a bespoke multi-depth generator (`600` unique child probes across `depth=1..3`, threshold auto-flipping into falsifiers, 3-tier coping ladders, and enforced `assertion_free: true`):

```bash
emotions families --json                                   # all 6 families & 60 emotions
emotions assess --text "Unverified high-risk bypass." \
                --confidence 0.95 --risk 0.72 --json       # 4-stage appraisal + conflict + audit
emotions deepen caution "Deploying unverified model" \
                --ops "tail_risk <= 0.10" --depth 2 --json # threshold auto-flips into falsifier
emotions eval affect --json                                # 22-case behavioral contract suite
```

> [!WARNING]
> **Strict `computational_affect` boundary:** Every payload explicitly declares `not_claimed: ["phenomenal_feeling", "biometric_ers", "oracle_truth"]`. This library never infers human affect from text or biometrics and never treats urgency as license to relax risk gates.

---

## 🔭 It generates questions nobody wrote — and can show the method works

Ranking a list someone typed cannot surprise you. So the engine also **generates** candidates from literature itself using **Swanson ABC linking**: if one body of work ties A to B, and another ties B to C, while A and C are virtually never studied together, then *"does A affect C via B?"* is an open question backed by bridge concepts and papers.

Swanson used this exact logic to propose fish oil for Raynaud's (1986) and magnesium for migraine (1988) — both from disconnected literatures, both later supported.

```bash
emotions discover "Fish oil" --corpus examples/discovery_corpus_demo.json
```

```
Fish oil  --[Blood viscosity]-->  Raynaud disease
    co-occurrence: 0 works   gap: 0.141421
    Q: Does Fish oil influence Raynaud disease, and is Blood viscosity the mechanism?
    evidence A-B: Dietary fish oil reduces blood viscosity in healthy volunteers
    evidence B-C: Blood viscosity abnormalities in Raynaud's syndrome
```

**No provider lock-in, no network required.** `DiscoveryClient` is a Python `Protocol` — run it offline against a local corpus (reading list, BibTeX export, proceedings dump) or point it at OpenAlex with caching.

### Then prove it, don't assert it

Hide everything after a cutoff year, discover from the past alone, and check which proposals appear in the held-out future:

```bash
emotions validate --corpus examples/discovery_corpus_timesplit_demo.json \
                  --cutoff 1986 --seeds "Fish oil"
```

```
cutoff 1986: 14 past docs → 3 proposals, 2 confirmed in 6 held-out docs
             hit_rate=0.67 | baseline=0.20 | lift=3.33x

  [CONFIRMED] Fish oil --[Blood viscosity]--> Raynaud disease
  [    —    ] Fish oil --[Plasma lipids]--> Dietary fibre
  [CONFIRMED] Fish oil --[Blood viscosity]--> Vasospasm
```

> [!IMPORTANT]
> **Hit rate alone would be a vanity metric.** In a dense corpus, random pairs would look "confirmed." Every `validate` run also pairs seed A against randomly drawn concepts and computes **lift**. Lift near `1.0` proves the method is doing nothing shuffling wouldn't — enforced by an automated dense-corpus collapse test. That makes lift an honest **floor, not a ceiling**.

---

## How it thinks

```mermaid
flowchart LR
    A["🎯 Domain + Topic<br/>+ ValueProfile"] --> B["Generate<br/>seeds · packs · LLM"]
    B --> C["Verify Gap<br/>OpenAlex · S2"]
    C --> D["Score<br/>6 axes"]
    D --> E["Gate<br/>risk · answerability"]
    E --> F["Diversify<br/>near-dup suppression"]
    F --> G["📋 Ranked Unknowns<br/>+ briefs + bands"]
    G --> H["🔬 Decompose<br/>one step further"]

    style A fill:#7c3aed,stroke:#5b21b6,color:#fff
    style G fill:#059669,stroke:#047857,color:#fff
    style H fill:#dc2626,stroke:#b91c1c,color:#fff
```

The load-bearing edge is **Verify Gap → Score**: finding related papers does *not* mean a question is answered (`related != answered`). If an LLM gap-reader cites a paper absent from the retrieved set, its verdict is **rejected**, not merged.

---

## 🌀 The loop: curiosity with causes and consequences

Here affect is **derived from what the search run actually found**, and it **steers what the engine does next**:

```bash
emotions explore --domain ai --steps 4
```

```
step 1  [ai]  4 new
    acted:    curiosity 0.69, hope 0.30, determination 0.25
    observed: humility 0.35, clarity 0.30, uncertainty 0.29, insight 0.26
    · n_candidates: 16 → 22
      because curiosity — Open, neglected gaps are worth casting wider for.
    · stay_the_course: False → True
      because hope — A live, reachable thread is running.
    · force_decompose: False → True
      because determination — A workable high-value target is live.
    → Determination called for the ladder rather than more breadth.

step 2  [ai]  0 new
    feels: boredom 0.93, curiosity 0.69, humility 0.35
    · diversity_threshold: 0.82 → 0.764
      because boredom — Ground already covered.
    · domain: ai → <caller picks a new one>
      because boredom — This vein is mined out; the honest move is to change ground.
    → Boredom pushed a change of ground.

step 3  [biology]  4 new
    feels: curiosity 0.71, humility 0.35, insight 0.26
```

Nothing hard-coded a script telling it to feel bored. It mined the same ground twice, yielded zero novel unknowns, and **boredom** is what that state produces — so it shifted domain.

```mermaid
flowchart LR
    R["Rank"] -->|"what did we find?"| A["Appraise"]
    A -->|"typed computational affect"| F["60-Emotion State"]
    F -->|"alter search parameters"| M["Modulate"]
    M --> T["Disclosed Memory"]
    T --> R
    style A fill:#7c3aed,stroke:#5b21b6,color:#fff
    style F fill:#dc2626,stroke:#b91c1c,color:#fff
```

| Signal | Fires when | Search Effect |
|---|---|---|
| **curiosity** | Open gaps, neglected, high stakes | Widens candidate pool (`n_candidates`) |
| **confusion** | Judges disagree, or answerability is low | Narrows focus, triggers `decompose` |
| **boredom** | Repeat ground yields zero novelty | Tightens dedup, switches domain |
| **hubris** | Confidence outran verified evidence | Forces literature lookup |
| **anxiety / fear** | Dual-use material or high tail risk | Tightens risk ceiling (`safety_monotonic`) |
| **skepticism** | Citations ungrounded in retrieved set | Forces soundness audit |
| **hope / determination** | Live, high-value reachable thread | Holds ground, forces step ladder |
| **frustration / exhaustion** | Repeated effort ruled nothing out | Halts loop cleanly and logs dead end |
| **elegance, respect, envy** | Aesthetic pull, lineage, social skew | Shown in `observed:` — **never obeys biases silently** |

> [!NOTE]
> **Affect can make a safety gate stricter, never looser.** `anxiety` and `fear` lower `max_risk`; nothing raises it. And `ValueProfile` weights are **never** silently mutated (`--affect-weights` is opt-in, capped at `±0.08`, and printed on every step).

---

## 🧭 Curiosity is not the only useful feeling

Curiosity asks **"what is worth investigating?"** — but researchers also feel **doubt** before committing a quarter, **anxiety** near dual-use domains, or urgency to **unblock** a stall or **pace** sustainable effort.

**Nine Stances** let you query the same `ValueProfile` ranking through nine orthogonal diagnostic lenses without ever distorting your underlying ranking weights:

```mermaid
flowchart LR
    R["📊 One ranked set<br/><i>ordered by your ValueProfile</i>"]
    R --> D["🔍 <b>doubt</b><br/>wrong about?"]
    R --> S["🛡️ <b>safety</b><br/>harm & review?"]
    R --> F["🎯 <b>focus</b><br/>first action?"]
    R --> C["🚪 <b>close</b><br/>what to stop?"]
    R --> T["✒️ <b>taste</b><br/>badly posed?"]
    R --> W["✨ <b>wonder</b><br/>most surprising?"]
    R --> V["🗺️ <b>survey</b><br/>who owns this?"]
    R --> U["🔓 <b>unblock</b><br/>what stalls us?"]
    R --> P["⏱️ <b>pace</b><br/>exhaustion / rhythm?"]
```

```bash
emotions stance doubt --domain ai --n 5
```

```
[doubt]  Which of these am I most likely to be wrong about?
driven by: skepticism, suspicion, hubris, humility, pride, shame, embarrassment

  · What measurable internal signals most reliably predict goal-misgeneralization…
      doubt_score: 0.84
      - scored heuristically — no judge looked at it
      - no literature was consulted, so the gap is unverified
      - confidence is low (0.24)
      - score band is wide (0.57) — weakly pinned

Not claimed: a re-ranking — the ValueProfile ordering you were given is unchanged.
```

```bash
emotions stance list                  # inspect all 9 stances & driving emotions
emotions stance unblock --domain ai   # surface bottlenecks without reranking
curl "localhost:8000/v1/stances/close?domain=ai"
```

**Zero dead emotions enforced in CI:** `tests/test_appraisal_coverage.py` and `tests/test_every_emotion_matters.py` verify that every one of the **60 emotions** actively steers search, drives a stance, owns `CuriosityEngine`, or drives a wired imaginative lens.

---

## 🕰️ Continuity — and imagination under quarantine

Affect that vanishes on process exit cannot build long-horizon context. **Alive** adds opt-out local continuity and quarantined generative lenses while preserving strict epistemic hygiene.

### Privacy-first memory defaults

| Surface | Persistent memory |
|---|---|
| CLI `emotions explore` | **On** — local JSON at `~/.artificial_emotions/memory.json` |
| Library `explore(...)` | **Off** (`persist_memory=False`) |
| MCP / HTTP | **Off** by default |

Opt out everywhere with `CURIOSITY_NO_MEMORY=1` (or `explore --no-memory`). Inspect, selectively forget, or wipe anytime: `emotions memory show | forget | reset`.

- **Scars, costs, temperament, and avoidance** surface disclosed, capped behavioral priors — never hidden motives.
- **Avoidance (`pattern_not_motive`)** reports questions encountered repeatedly without selection; it never pretends to know *why*.
- **`emotions dream`** performs **explicit offline reanalysis** of your local history (catching stale domain scars only after newer domain successes) — never automatic, never backgrounded.

```bash
emotions memory avoiding
```

![emotions memory avoiding — pattern, not motive](docs/media/avoidance.svg)

### Quarantined imagination (`honesty: "imagined_not_retrieved"`)

```bash
emotions imagine list
emotions imagine premortem --domain ai --n 5
emotions imagine transfer --seed "Fish oil" --corpus examples/discovery_corpus_timesplit_demo.json
```

Synthesized items travel strictly under `imagined` (`confidence: null`) and never mix into retrieved evidence lists. **Wired lenses**: `premortem`, `harm_scenario`, `rehearsal`, `eulogy`, `reformulation`, `counterfactual`, plus corpus-gated `transfer` (**≈5×** validation lift on the bundled timesplit corpus).

---

## 🔬 Going deeper: `decompose`

Ranking picks the right frontier. `decompose` turns one unknown into concrete experimental leverage without collapsing into an answer generator:

```bash
emotions decompose \
  "Which evaluation protocols most reduce sandbagging when models detect testing?" \
  --ops "Capability gap <= 5% versus hidden probes." --depth 2
```

```mermaid
flowchart TD
    Q["❓ The unknown"] --> M["📏 Measurement<br/>what makes this observable?"]
    Q --> B["⚖️ Baseline<br/>what does nothing look like?"]
    Q --> X["⚙️ Mechanism<br/>what would have to hold?"]
    Q --> C["🎭 Confound<br/>what else explains it?"]
    Q --> D["🚧 Boundary<br/>where does it stop holding?"]

    X --> X1["distinguish candidate mechanisms"]
    X --> X2["where would a mechanism fail?"]
    C --> C1["separate effect from confound"]
    C --> C2["where do they look identical?"]

    style Q fill:#dc2626,stroke:#b91c1c,color:#fff
    style X fill:#7c3aed,stroke:#5b21b6,color:#fff
    style C fill:#7c3aed,stroke:#5b21b6,color:#fff
```

> [!NOTE]
> **Assertion-free by test enforcement.** `assert_free()` scans every string emitted by `decompose` and `deepen` for assertion phrasing, shipping with `assertion_free: true`. Even numeric thresholds like `Capability gap <= 5%` automatically flip into refutation criteria (`refuted if Capability gap > 5%`).

---

## 🜂 Mixes & sustained ambivalence

Rather than flattening opposing signals into a misleading average, `emotions mix` preserves **named 2-part Plutchik dyads**, **3-part triads**, PAD trajectories, and **ambivalence across 13 opposition axes**:

```bash
emotions mix conviction=45 doubt=40 urgency=15 --json
```

```jsonc
{
  "ambivalence": {
    "score": 0.756,
    "pairs": [{ "components": ["conviction", "doubt"], "axis": "epistemic" }]
  },
  "pad": { "P": 0.113, "A": 0.510, "D": 0.305 },
  "felt_simulation": {
    "computational_only": true,
    "intensity": 0.483,
    "inner_monologue":
      "Computational affect: primary=conviction; blend=doubt=40% and urgency=15%;
       mood=ambivalent, mid-arousal, empowered (intensity=0.48);
       ambivalence(conviction, doubt)=0.76 — do not collapse the mix.
       Honesty: computational_affect; does not feel."
  }
}
```

---

## 🔌 Use it from anywhere

```mermaid
flowchart LR
    CLI["⌨️ CLI<br/>emotions"] --> E(("Engine"))
    PY["🐍 Python<br/>CuriosityEngine"] --> E
    MCP["🔗 MCP stdio<br/>tiered tools"] --> E
    HTTP["🌐 HTTP<br/>/v1 API"] --> E
    OAI["🤖 OpenAI tools<br/>function schemas"] --> E
    style E fill:#059669,stroke:#047857,color:#fff
```

<details>
<summary><b>⌨️ CLI</b> — discovery, affect layer, per-emotion deepening, and offline evals</summary>

<br/>

```bash
emotions discover "Fish oil" --corpus examples/discovery_corpus_demo.json
emotions validate --corpus examples/discovery_corpus_timesplit_demo.json --cutoff 1986 --seeds "Fish oil"
emotions explore --domain ai --steps 5
emotions spark --domain biology --profile alignment_lab --json
emotions families --json
emotions assess --text "Unverified claim at high risk." --risk 0.72 --json
emotions deepen caution "Deploying unverified model" --ops "tail_risk <= 0.10" --depth 2 --json
emotions stance doubt --domain ai --n 5
emotions decompose "Which mechanism explains X?" --depth 2
emotions imagine premortem --domain ai
emotions memory show
emotions dream
emotions compare-profiles --a humanity_default --b alignment_lab
emotions mix curiosity=40 confusion=30 awe=30 --json
emotions eval affect --json
emotions pack check
```

Domains: `ai` · `biology` · `physics` · `climate` · `medicine` · `materials` · `social` · `energy` · `general`

*(`curiosity` and `curiosity-mcp` remain supported as legacy CLI aliases.)*

</details>

<details>
<summary><b>🐍 Python</b> — embed ranking, decomposition, and the 6-family affective engine</summary>

<br/>

```python
from artificial_emotions import (
    AffectiveInput,
    CuriosityConfig,
    CuriosityEngine,
    assess_situation,
    deepen_emotion,
    provoke,
)
from artificial_emotions.decompose import decompose_ranked
from artificial_emotions.emotional_core import ArtifactFrame, GoalFrame

pack = provoke(domain="ai", n=5, fast=True, profile_name="alignment_lab")
print(pack["inject"])                      # escaped host directives + top unknowns

results = CuriosityEngine(
    CuriosityConfig(domain="climate", n_return=5, use_literature=False)
).run()

plan = decompose_ranked(results[0], depth=2)
assert plan["assertion_free"] is True

report = assess_situation(
    AffectiveInput(
        artifact=ArtifactFrame(artifact_id="draft", text="Bold unverified claim", claims=["c1"], stated_confidence=0.9),
        goal=GoalFrame(goal_id="deploy", importance=0.8, reversibility_class=1),
    )
)
deep = deepen_emotion("caution", target="Deploy gate", depth=2, operationalization="tail_risk <= 0.10")
```

</details>

<details>
<summary><b>🔗 MCP</b> — Cursor, Claude Desktop, Claude Code, Copilot, Continue, Windsurf</summary>

<br/>

```bash
emotions-mcp        # or: python -m artificial_emotions.mcp_server
```

```json
{
  "mcpServers": {
    "artificial-emotions": {
      "command": "/path/to/Artificial-Emotions/.venv/bin/python",
      "args": ["-m", "artificial_emotions.mcp_server"]
    }
  }
}
```

Use `CURIOSITY_MCP_TIER=core|investigate|affect|research` to scope the exposed toolset. See [`registry.py`](src/artificial_emotions/agent_tools_pkg/registry.py) and [docs/PLUGINS.md](docs/PLUGINS.md) for host-specific recipes. Persistence stays **off** on MCP by default.

</details>

<details>
<summary><b>🌐 HTTP + OpenAI tools</b> — local FastAPI server and function-calling schemas</summary>

<br/>

```bash
emotions serve      # 127.0.0.1:8000 — interactive docs at /docs
```

| Route | Purpose |
|---|---|
| `GET\|POST /v1/curiosity/provoke` | Fast investigation pack with escaped host directives |
| `POST /v1/curiosity/run` | Full gap-verified ranking pipeline |
| `POST /v1/curiosity/decompose` | Assertion-free sub-questions, first observation & falsifiers |
| `POST /v1/curiosity/explore` | Multi-step loop: appraise → feel → modulate → disclose |
| `GET /v1/families`, `POST /v1/families/{family}/assess`, `POST /v1/affect/assess` | 6-family assessment & multi-frame appraisal |
| `GET /v1/affect/deepen`, `POST /v1/affect/deepen/{emotion}` | Per-emotion probes, falsifiers & coping tiers |
| `GET /v1/stances`, `/v1/stances/{stance}` | All 9 non-reranking affective stances |
| `POST /v1/emotions/mix` | Multi-component blend, PAD & ambivalence |
| `POST /v1/export/unknowns` | Ranked-set JSON export (no arbitrary webhooks) |
| `GET /v1/agent`, `GET /v1/agent/tools` | Capability guide & OpenAI-compatible tool schemas |
| `GET /health`, `/ready` | Liveness and offline readiness |

Auth is opt-in via `CURIOSITY_API_KEY` (bearer token); non-loopback `--host 0.0.0.0` binding is refused unless `CURIOSITY_ALLOW_NONLOCAL_BIND=1`. Neither is TLS or a WAF; treat `emotions serve` as local/self-hosted tooling.

</details>

---

## How the ranking works

```
                (Impact^α · Neglectedness^β · Tractability^γ · Surprise^δ) · Answerability · (1 − Risk)
curiosity  =  ─────────────────────────────────────────────────────────────────────────────────────────
                                              cost + ε
```

A **geometric mean** preserves weak-link discipline: near-zero tractability or unaddressed safety risk collapses the score instead of being averaged away by hype.

| Axis | Question Asked | Integrity Guardrail |
|---|---|---|
| **Impact** | What changes if answered? | Stake language only — citation counts *never* inflate it |
| **Neglectedness** | Is anyone already working here? | Literature density and answer pressure attenuate score |
| **Tractability** | Can progress happen now? | Weakest-link geometric drag |
| **Surprise** | Would an answer move priors? | Explicitly `not_evsi` — never claimed as formal EVSI |
| **Answerability** | Is it posed sharply enough? | Vague multi-clause programmes get penalized |
| **Risk** | Dual-use / safety tail hazard | Heuristic screen, **not** a biosecurity oracle |

---

## Why you can trust the numbers

<table>
<tr><td width="50%" valign="top">

**🚫 Hallucinated citations are rejected**
Any LLM gap-reader citing a paper absent from retrieved works has its verdict discarded and the heuristic estimate preserved with explicit annotations.

**🚫 No vanity accuracy metric**
Single accuracy percentages hide causal bugs. The emotional eval suite enforces a 22-case multi-category behavioral contract (`emotions eval affect`) with pass/fail diagnostics.

**🚫 Tool descriptions are linted**
`mcp_lint.py` rejects manipulative copy or dropped honesty disclaimers inside tool schemas and prompt instructions in CI.

</td><td width="50%" valign="top">

**🚫 No silent consensus**
`compare-profiles` displays two value systems side by side with Kendall's $\tau$ — structurally refusing to collapse disagreement into fake agreement.

**🚫 Byte-reproducible outputs**
Identical offline inputs yield byte-identical JSON across distinct `PYTHONHASHSEED` values.

**🚫 Monotonic safety bounds**
Mitigating factors cannot pull high-risk items below safety review thresholds; safety emotions preempt scalar excitement in conflict resolution.

</td></tr>
</table>

Scores remain **heuristic decision aids, not calibrated probabilities**. Read [docs/LIMITS.md](docs/LIMITS.md) before treating any score or band as ground truth.

---

## Verify it yourself

```bash
pip install -e ".[dev]"
pytest -q --cov --cov-report=term-missing     # 1433 passed · 91% · floor enforced
ruff check src tests examples && ruff format --check src tests examples
```

- **Tests:** **1,433 passing** across unit, API, MCP, failure-mode (F1–F15), hysteresis dynamics, safety-audit, 6-family UQ, 60-emotion deepener, agent hardening, and offline eval suites.
- **Line coverage:** **91%** measured against an enforced **88%** floor (`pyproject.toml`).
- **Package distribution:** Published on PyPI (`artificial-emotions==1.1.0`) and tested across Python **3.11, 3.12, and 3.13**.

---

## Documentation

| Doc | Focus |
|---|---|
| [**docs/INDEX.md**](docs/INDEX.md) | Documentation directory |
| [**docs/ARCHITECTURE.md**](docs/ARCHITECTURE.md) | 6-family pipeline, Alive continuity, quarantine & trust boundaries |
| [**docs/LIMITS.md**](docs/LIMITS.md) | Verified capabilities, honest bounds & failure modes (F1–F15) |
| [**docs/EMOTIONS.md**](docs/EMOTIONS.md) | 60-emotion catalog, 9 stances, mixing & affect safety |
| [**docs/PLUGINS.md**](docs/PLUGINS.md) | MCP, HTTP, OpenAI tool schemas & LangGraph host recipes |
| [**docs/PROOFS.md**](docs/PROOFS.md) | Reproducible validation & collapse demonstrations |
| [**docs/ROADMAP.md**](docs/ROADMAP.md) | Completed milestones & remaining v1.1 priorities |
| [**CHANGELOG.md**](CHANGELOG.md) | Release history (`[1.1.0]`, `[1.0.1]`, `[1.0.0]`, `[Unreleased]`) |
| [**examples/**](examples/README.md) | Sample corpora, JSON schemas & reproducible artifacts |

---

## Contributing & Security

Domain packs, seed questions, behavioral eval fixtures, and honesty patches are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). One rule sits above everything else: **never add a claim the code cannot back.** Any caveat travels *inside* the structured payload itself.

**Security:** Keep secrets in untracked `.env` files. `emotions serve` binds to `127.0.0.1` by default and refuses `0.0.0.0` without `CURIOSITY_ALLOW_NONLOCAL_BIND=1`. Report security issues privately rather than opening a public issue.

---

<div align="center">

**MIT Licensed** · [LICENSE](LICENSE)

### *The best question is worth more than a fast answer.*

</div>
