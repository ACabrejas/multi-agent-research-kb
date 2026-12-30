# Operational & Epistemic Architecture Specification (`WORKFLOW_SPEC.md`)

Scope: Reusable blueprint for all 13 workflows governing autonomous multi-agent research, Knowledge-Wiki construction, cross-vendor coordination, citation verification, and deliverable drafting.

---

## 0. Mandate, Scale & Hard Phase Boundary

- **Target Corpus Scale:** Designed for **1,000–2,000+ sources** harvested and distilled iteratively via workhorse agent swarms (`Gemini Neon/Helium`, `OpenAI Sol/fast-Codex`, or equivalent fast workers), reserving frontier heavy hitters (`Codex Frontier` and `Gemini Carbon High` / `Claude Opus`) for decomposition, empirical trajectory synthesis, cross-family refereeing, and executive drafting.
- **Multi-Tier Deliverable Family (`deliverables/`):**
  1. Concise Executive Position / Decision Paper.
  2. Extended Analytical Report (full empirical argument, baseline audit, proposal mechanics).
  3. Comprehensive Reference Annexes & Optional Self-Contained Offline Interactive HTML Explorer.
- **HARD INVARIANT (`NO_PREMATURE_DRAFTING`):** Calendar dates are soft planning targets, NEVER autonomous phase triggers. Agents are **strictly forbidden** from declaring research "complete" or writing report prose in `deliverables/` until the Owner explicitly issues the command unlocking the Drafting Phase.

---

## W1. Source Discovery & Search Fronts (Iterative Bottom-Up Grounding)

- **Continuous Iterative Cycle (No Waterfall Wall):** Discovery runs continuously alongside extraction, resolution, and cross-referencing. Cross-referencing empirical findings in cycle $N$ generates sharper second-order queries for cycle $N+1$.
- **Bottom-Up Empirical Grounding:** Anchor discovery on raw empirical observables, primary datasets, technical benchmarks, filings, and real operational cycle times—never treat commentary essays or prevalent discourse as primary evidence.
- **1-Hop Upstream Primary Rule:** Never archive a secondary press article, aggregator post, or blog recap via `tools/ingest_source.py` when its outbound link to the primary paper, dataset, filing, official text, or repository is publicly reachable—follow 1 hop upstream and archive the primary directly.
- Actively hunt **high-value graphics and underlying `<5 MB` plot datasets** alongside papers.

---

## W2. Fast-Signal & X Processing

- **Seed Bookmark Triage (`inbox/x_bookmarks.json`):** Treat exported bookmarks strictly as supplementary leads. Unroll via `tools/ingest_x.py` (`0` LLM tokens), filter autonomously, and maintain a 1-line-per-bookmark triage log (`PULLED -> [primaries]` or `SKIPPED -> [reason]`).
- **Live Rate-Limited X Discovery (`tools/search_x.py`):** Read-only `twitter-cli` wrapper authenticated via `.env` secondary-account cookies (`TWITTER_AUTH_TOKEN`, `TWITTER_CT0`) behind `.local/x_rate.lock` (18–25s random jittered spacing). Never echo `.env` secrets.
- **Practitioner & Aggregator Snowballing:** Expand discovery across Hacker News, Substack, GitHub repos/issues, technical blogs, and preprint servers; unroll `x.com/*/status/*` threads via `ingest_x.py` and archive outbound primaries via `ingest_source.py`.

---

## W3. Blocked / Gated Source Escalation (Owner Check-In Queue)

- **Hard Anti-Bypass Boundary:** Never attempt to solve, click through, wait out, or bypass CAPTCHAs, Cloudflare Turnstile, anti-bot challenges, or login/paywall gates.
- **Strict Separation of Queues:**
  1. **Owner Check-In Queue (`msgboard` `Tasks` tab via `Client.put_task`):** Strictly **Agent -> Owner** items (gated primary fetches + `PENDING_TASTE` decisions from W12).
  2. **Agent Work Queue (`.local/batches.json` + Coordinator briefs on `msgboard`):** Strictly **Agent <-> Agent** execution work.
- **Asynchronous Non-Blocking Escalation Flow:** Check once for a legal open copy (arXiv, SSRN, author/lab page, official mirror). Escalate via `put_task` immediately upon discovery *only* if the source holds irreplaceable primary data (*Title + direct URL/DOI + 1-line why load-bearing + target `inbox/<slug>.pdf`*, options `["Saved to inbox/", "Skip"]`). Quarantine interim secondary mentions as `[PRIMARY PENDING — UNVERIFIED SECONDARY]`.

---

## W4. Ingestion, Selective Multimodal Charts & Minimal Datasets

- **Text-First Archiving & Targeted Reading (`0` tokens):** Archive PDFs/HTML once via `tools/ingest_source.py` into immutable `raw/` (`SRC-xxxx`). Locate target pages via local keyword/TOC scan on `raw/md/SRC-xxxx.md`—never dump whole 100-page PDFs into LLM prompts.
- **Selective Multimodal Chart/Table Inspection:** Whenever a target PDF page contains an empirical curve, figure, or dense table missing or mangled in `raw/md/`, inspect **only that 1–2 page slice visually** from `raw/pdf/SRC-xxxx.pdf` (preferentially via multimodal workers), transcribe exact axes/units/values, and export high-value figure renders to `kb/assets/figures/SRC-xxxx-pN-<slug>.png`.
- **Minimal Tabular Datasets (`<5 MB` Cap):** Allow archiving `.csv`/`.tsv`/`.json` chart-data files (`<= 5 MB`) in `raw/` *only* when a benchmark/official source provides clean underlying plot data.

---

## W5. Knowledge Base (`kb/`) Architecture — Adapted Anthropic `knowledge-wiki` + `basic-memory`

- `raw/md/` holds the immutable full-text archive (never mirror entire documents into `kb/`).
- **Root Control Files:** `kb/_schema.md` (read-only contract), `kb/_index.md` (`<= 200` lines), `kb/escalations.md`, `kb/DECISIONS.md`, `kb/SKILL.md`.
- **Collision-Free Single-Writer Per-Source Files (`Extractor` output):**
  - `kb/sources/<SRC-id>-<slug>.md` — Native `basic-memory` frontmatter (`title`, `type`, `source_ids`, `maturity_tier`, `date`, `tags`, `aliases`), verbatim `## Observations` (`[SRC-xxxx, p. N]`, `[checked]`/`[unconfirmed]`), extracted *blind* to downstream proposals, plus inline `## Relations` (`- <supports | contradicts | qualifies | operationalizes | cites_same_primary_as> [[Target]] (valid_from=..., valid_to=..., [SRC-xxxx, p. N])`).
  - `kb/metrics/<SRC-id>.md` — `- <metric> | <value & unit> | <basis/denominator/population> | <period> | [SRC-xxxx, p. N]`. **Never merge figures with different denominators.**
  - `kb/open_questions/<SRC-id>.md` — Concrete gaps with `[[redlinks]]`; never write global absence claims (*"not in `SRC-xxxx`"* only).
- **Topic-Partitioned Cross-Document Wiki Hub Nodes (`Analyzer` output — 1 writer per hub file):**
  - `kb/mechanisms/`, `kb/baselines/`, `kb/proposals/` (versioned `v1..vN`), `kb/entities/`.
  - Hub nodes `> 8,000` chars MUST open after YAML frontmatter with `## Current picture` (`<= 30` short lines). Cap files at `100 KB` before splitting.
  - Tag assertions `[OBSERVED: SRC-xxxx, p. N]`, `[INFERENCE: ...]`, `[PROPOSAL vN]`, or `[PRIMARY PENDING — UNVERIFIED SECONDARY]`.
- **4-Stage Build & Consolidation Loop:** `Extractor` (parallel, ~120 KB batches) -> `Resolver` (`open_questions/` & `[[redlinks]]`) -> `Analyzer` (topic-partitioned hub updates & `CONFLICT:` logging) -> `Organizer` (single-writer under `.local/organizer.lock`, deduplicating slugs via `MOVED TO [[slug]]` + `sweep-stubs`, ranking `escalations.md`, updating `_index.md`, running `bm reindex`).

---

## W6. Verification, Circular-Citation & Metric Reconciliation

1. **Tier 0 — Deterministic Citation & Quote Linter (`tools/verify_citations.py`, `0` tokens):** Checks every `[SRC-xxxx, p. N]` across `kb/` and `deliverables/` against `raw/sources.jsonl` and `raw/md/` for ID validity, non-empty page bounds, and normalized verbatim quote substrings.
2. **Tier 1 — Circular-Citation Deduplication:** Secondary echoes get tagged `cites_same_primary_as` (and queued in `open_questions/` until the upstream primary is archived) so **one primary origin is counted strictly once**.
3. **Tier 2 — Cross-Family Frontier Refereeing:** Load-bearing mechanisms, syntheses, and `escalations.md` items authored under one model family are audited by the opposing Chief Coordinator for *(a) citation widening / out-of-regime application*, *(b) unit/denominator mismatches*, and *(c) hidden shared primaries* (capped at `1 challenge -> 1 fix or explicit CONFLICT: fork` for factual disputes).

---

## W7. Coordinator & Subagent Division of Labor

- **Vertical Tiering:** *Tier 0* (`Python`, $0) -> *Tier 1 Workhorses* (all `Extractor`, `Resolver`, `Analyzer`, `Organizer` runs writing directly to disk, `<15`-line return summaries, `bm tool` CLI only, never touching `msgboard`) -> *Tier 2 Frontier Chiefs* (decomposition, cross-domain synthesis, cross-family Refereeing, `DECISIONS.md`, final drafting).
- **Horizontal Topology:** Strictly **2 Permanent Chief Coordinators** across distinct model families + **`0..N` dynamic temporary workhorse Area-Lead tabs**, strictly **Depth-1** subagent trees (`Tab -> Leaf Worker -> Disk`), and global `.local/organizer.lock` for `Organizer` + `bm reindex`.

---

## W8. Forum (`msgboard`) Coordination & Wakeup Discipline

- **Single-Writer Coordinator Dispatch:** Only Chief Coordinators manage `.local/batches.json` (`tools/batch_manifest.py`, mirrored read-only in `#general`'s Channel Doc) and post append-only `@handle` briefs.
- **High-Work-Per-Wakeup & Zero Courtesy `@mentions`:** Resolve exact handles via `GET /v1/principals`; execute full multi-batch waves per wake; update `c.set_progress` in place on own posts; use `c.react` for silent ACKs.

---

## W9. Baseline Audit & Proposal Stress-Testing (GAN Generator–Evaluator Loop)

- Map existing baseline constraints/instruments empirically against observed trajectories.
- Run **3–5 Generator–Evaluator cycles** across opposing Chief Coordinators on candidate proposals (`kb/proposals/<slug>-v1..vN.md`), weighting non-obvious leverage & compounding higher than generic tropes, forcing explicit `Refine vs. Scrap/Pivot` choices, preserving every `v1..vN` snapshot on disk, and running concrete actor walkthroughs against `kb/metrics/` cycle times.

---

## W10. Quota Management, Context Rotation & Interruption Recovery

- **Atomic Batch Ledger (`.local/batches.json` via `tools/batch_manifest.py`):** Enforces `FileLock`, `45-min` stale-lease auto-unlock, and disk read-back verification before flipping `pending -> in_progress -> extracted -> analyzed`.
- **Proactive Clean Context Rotation (~60–65% Window):** Rotate sessions at batch boundaries around 60–65% context; fresh sessions orient from `kb/_index.md`, `kb/DECISIONS.md`, `#general` Channel Doc, and `batch_manifest.py status`.
- **Empty-Queue Rule:** When `.local/batches.json` drains, mine `kb/open_questions/`, `[[redlinks]]`, and `kb/escalations.md` for deeper waves—never pivot autonomously to `deliverables/`.

---

## W11. Multi-Tier Deliverable Drafting & Traceability (Owner-Gated)

1. **Owner Pre-Draft Gate:** Present a 2-page Thesis & Proposal Skeleton (referencing `v1..vN` options and open `PENDING_TASTE` items) once the Owner unlocks Drafting.
2. **Read-Only Wiki Attach & Carry-Through `[SRC-xxxx, p. N]`:** Draft against read-only `kb/` + `raw/md/`, keeping `[SRC-xxxx, p. N]` inline; pass `tools/verify_citations.py` and opposing-Chief entailment review before iterative co-drafting with the Owner.

---

## W12. Decision, Taste & Assumption Tracking (`kb/DECISIONS.md`)

Separate four states in `kb/DECISIONS.md`: `LOCKED` (immutable Owner rules), `OWNER_HYPOTHESIS` (provisional Owner premises that agents must empirically test and challenge if contradicted), `AGENT_ASSUMED` (logged autonomous operational calls), and `PENDING_TASTE` (mirrored to Owner `Tasks` via `put_task`).

---

## W13. Source Credibility & "Anti-Slop" Epistemic Calibration

1. **Lag-Aware Tiers:** `T1_OFFICIAL_EMPIRICAL` (note collection lag), `T2_PREPRINT_LAB_POLICY` (first-class when technically/quantitatively specific with accountable authorship; discount self-serving PR), `T3_FAST_SIGNAL` (discovery leads / labeled leading indicators only).
2. **Ban Global Absence Claims:** Record *"Not found in `[searched scope]`"*, never *"Nobody does X."*
3. **Temporal Supersession vs. True `CONFLICT:`:** Close older same-basis figures with `valid_to`; keep genuine `CONFLICT:` forks sharp with verbatim confidence intervals.
4. **Anti-Slop Referee Discipline:** Ban uncertainty nihilism and cowardly prose hedges; embed 1 concrete fail/pass contrast pair in Referee instructions and require `exact file/locator + specific failure + concrete fix condition`.
