# Operational & Epistemic Architecture Specification (`WORKFLOW_SPEC.md`)

Scope: Reusable blueprint for all 13 workflows governing autonomous multi-agent research, Knowledge-Wiki construction, cross-vendor adversarial verification, citation verification, and deliverable drafting.

---

## 0. Mandate, Epistemic Philosophy & Hard Phase Boundary

- **Bottom-Up Automated Research (No Arbitrary Source-Count Target):** Combine rigorous empirical data (`T1`/`T2`) with fast-moving primary technical and practitioner signals (`T2`/`T3`) to interrelate evidence and surface **emergent hypotheses** (`kb/hypotheses.md`). **There is no fixed source-count target**—volume is not progress. Cycle shifts are driven by relevance yield, consolidation quality, and marginal novelty, not raw file counts.
- **Single Chief Coordinator + On-Demand Cross-Family Referee Model (Option 1):** One persistent Chief Research Coordinator—Antigravity / Gemini Neon (resolved dynamically via `GET /v1/mrmak`)—owns the continuous `Wake → Dream → Tournament` loop, all `kb/` hub organization, `kb/hypotheses.md`, `notes/CURRENT_SYNTHESIS.md`, `kb/_index.md`, `bm reindex`, and `#general` executive briefings. Primary 5-hour workhorses run on managed **Gemini Helium** (Triage, clean text-layer `Extractor`, `Organizer` chores) and **Gemini Neon** (open-ended discovery, hub `Analyzer`, `W4` visual PDFs) via `MRMAK_GEMINI_CLI`, secondary/quantitative/overflow workhorses run on managed **Codex Luna & Sol** (`MRMAK_CODEX_CLI`), and high-stakes cross-family adversarial refereeing (`W6` Core Spine audits, `W9` proposal GAN stress-tests, and Phase-2 Dream blind anti-anchoring counter-takes & recombinations) runs on fresh, stateless managed **Codex Astra** workers (`MRMAK_CODEX_CLI`, `gpt-6.3-astra:medium/high`). Persistent dual-lead coordination is retired to eliminate split-brain compaction and wake deadlocks.
- **Multi-Tier Deliverable Family (`deliverables/`):**
  1. Concise Executive Position / Decision Paper.
  2. Extended Analytical Report (full empirical argument, baseline audit, proposal mechanics).
  3. Comprehensive Reference Annexes & Optional Self-Contained Offline Interactive HTML Explorer.
- **HARD INVARIANT (`NO_PREMATURE_DRAFTING`):** Calendar dates are soft planning targets, NEVER autonomous phase triggers. Agents are **strictly forbidden** from declaring research "complete" or writing report prose in `deliverables/` until the Owner explicitly issues the command unlocking the Drafting Phase.

---

## W1. Source Discovery, Relevance Filter & Iterative Wake Sprints

- **Budgeted `Wake` Sprints (Paired With Mandatory `Dream` Consolidation):** Discovery never runs as an unbounded firehose. Each `WAKE` sprint targets specific empirical gaps, competing hypotheses in `kb/hypotheses.md`, or open questions in `kb/open_questions/_backlog.md`, harvesting ~20–40 high-signal `TIER A` sources per sprint before rotating into a mandatory `DREAM` pass (`W5`/`W10`).
- **Bottom-Up Empirical Grounding:** Anchor discovery on raw empirical observables, primary datasets, technical benchmarks, filings, and real operational cycle times alongside fast-moving practitioner post-mortems and technical blogs—never treat commentary essays or prevalent discourse as primary evidence.
- **1-Hop Upstream Primary Rule:** Never archive a secondary press article, aggregator post, or blog recap via `tools/ingest_source.py` when its outbound link to the primary paper, dataset, filing, official text, or repository is publicly reachable—follow 1 hop upstream and archive the primary directly.
- Actively hunt **high-value graphics and underlying `<5 MB` plot datasets** alongside papers.
- **Mandatory `Triage-Before-Extract` Gate:** Every newly archived source (except Owner `inbox/` uploads, which automatically enter as top-priority `TIER A`) MUST pass a cheap metadata/title/first-2KB relevance screen **before** deep extraction or hub writing:
  - **`TIER A` (Core Signal — Extract & Analyze):** Directly tests active hypotheses, empirical trajectories, physical/operational constraints, or decision-relevant baselines.
  - **`TIER B` (Supporting — Fold Only):** Valid background data that belongs as 1–3 rows inside an existing canonical hub rather than its own standalone mechanism file.
  - **`TIER C` (Off-Topic / Low-Yield — Quarantine Immediately):** Off-scope material or noisy commentary unrelated to the research mandate. Mark `triaged_skip` immediately via `tools/batch_manifest.py complete <SRC> --stage triaged_skip --reason "..."` (`raw/` stays immutable; `0` extraction, open-question, or W6 referee tokens spent).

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
- **Administrative / Task Wake Separation:** An Owner response to a `Tasks` item (*"Saved to inbox/"* or *"Skip"*) is an **administrative wake**, NOT a research-sprint trigger. It authorizes only acknowledging/logging/ingesting (or marking skipped) that specific item and returning to the prior operating state—never overriding an explicit Owner pause.

---

## W4. Ingestion, Selective Multimodal Charts & Minimal Datasets

- **Text-First Archiving & Targeted Reading (`0` tokens):** Archive PDFs/HTML once via `tools/ingest_source.py` into immutable `raw/` (`SRC-xxxx`). Locate target pages via local keyword/TOC scan on `raw/md/SRC-xxxx.md`—never dump whole 100-page PDFs into LLM prompts.
- **Selective Multimodal Chart/Table Inspection:** Whenever a target PDF page contains an empirical curve, figure, or dense table missing or mangled in `raw/md/` (or a rasterized PDF print whose body text layer is absent), inspect **only that 1–2 page slice visually** from `raw/pdf/SRC-xxxx.pdf` (offloaded preferentially to managed Gemini Neon workers to protect coordinator context), transcribe exact axes/units/values, and export high-value figure renders to `kb/assets/figures/SRC-xxxx-pN-<slug>.png`.
- **Minimal Tabular Datasets (`<5 MB` Cap):** Allow archiving `.csv`/`.tsv`/`.json` chart-data files (`<= 5 MB`) in `raw/` *only* when a benchmark/official source provides clean underlying plot data.

---

## W5. Knowledge Base (`kb/`) Architecture — `Wake → Dream → Tournament` + `basic-memory`

Combines Anthropic's `knowledge-wiki` + offline **Dreaming** consolidation, DeepMind *AI Co-Scientist* competitive hypothesis evolution, and OpenAI *Deep Research* branch-saturation discipline over local Markdown indexed by `basic-memory`.

### Directory & File Contract (`kb/` & `notes/`)
- `raw/md/` holds the immutable full-text archive (never mirror entire documents into `kb/`).
- **Root Control & Living Synthesis Files:**
  - `kb/_schema.md` — Read-only contract read first by every worker.
  - `kb/_index.md` — Strictly capped at `<= 200` lines (`## Where to start` `<= 40` lines + 1-line-per-file domain catalog). Maintained by `Organizer` under `.local/organizer.lock`.
  - `kb/hypotheses.md` — **Bottom-up emergent hypothesis tournament pool** (`Core Spine` / `Contender` / `Speculative` / `Falsified` / `Archived`). Explicitly separates **`Established Baseline Facts`** (observation-only background anchors excluded from tournament competition) from **`Active Strategic Hypotheses`** competing on a **5-axis Tournament Rubric** (*cross-domain explanatory reach*, *novelty vs. orthodoxy*, *empirical support + sharpest counterevidence*, *decision leverage if true*, and *discriminative power against rivals*). Early `OWNER_HYPOTHESIS` items enter here as ordinary testable entries.
  - `notes/CURRENT_SYNTHESIS.md` — **Living 1–2 page executive state** refreshed at every Dream pass: current `Core Spine` thesis threads, sharpest unresolved tensions/`CONFLICT:` forks, highest-leverage evidence gaps, and the targeted agenda for the next `WAKE` sprint.
  - `kb/escalations.md` — Ranked high-stakes empirical anomalies, bottlenecks, and irreducible `CONFLICT:` forks.
  - `kb/DECISIONS.md` — W12 Decision, Taste & Starting-Premise register.
  - `kb/SKILL.md` — `<40`-line reader guide maintained by `Organizer`.
  - `kb/open_questions/_backlog.md` — **Single ranked active gap backlog (capped at `<= 30` hypothesis-decisive questions)** using `[[redlinks]]` to steer the next `WAKE` sprint. **Do NOT create one `kb/open_questions/<SRC-id>.md` file per source.**
  - `kb/archive/` — Quarantine folder for `TIER C` off-topic captures, folded `TIER B` micro-files, and 2-sprint-expired exploratory notes. Excluded from default `tools/verify_citations.py` scans and from Basic Memory 1.1 indexing via paired-negation rules in `kb/.gitignore` (`/archive/` + `!/archive/`, keeping archived files Git-tracked).
- **Collision-Free Single-Writer Per-Source Files (`Extractor` output for `TIER A` sources only):**
  - `kb/sources/<SRC-id>-<slug>.md` — Native `basic-memory` frontmatter (`title`, `type`, `source_ids`, `maturity_tier`, `date`, `tags`, `aliases`), verbatim `## Observations` (`[SRC-xxxx, p. N]`, `[checked]`/`[unconfirmed]`), extracted *blind* to downstream proposals, plus inline `## Relations` (`- <supports | contradicts | qualifies | operationalizes | cites_same_primary_as> [[Target]] (valid_from=..., valid_to=..., [SRC-xxxx, p. N])`).
  - `kb/metrics/<SRC-id>.md` — `- <metric> | <value & unit> | <basis/denominator/population> | <period> | [SRC-xxxx, p. N]`. **Never merge figures with different denominators.**
- **Topic-Partitioned Cross-Document Wiki Hub Nodes (`Analyzer` output — strictly 1 writer per hub file):**
  - `kb/mechanisms/` (**capped at `<= 60` active canonical hubs**—fold new findings into existing hubs instead of spawning sentence-titled micro-files), `kb/baselines/`, `kb/proposals/` (versioned `v1..vN`), `kb/entities/`.
  - Hub nodes `> 8,000` chars MUST open after YAML frontmatter with `## Current picture` (`<= 30` short lines). Cap files at `100 KB` before splitting.
  - Tag assertions `[OBSERVED: SRC-xxxx, p. N]`, `[INFERENCE: ...]`, `[PROPOSAL vN]`, or `[PRIMARY PENDING — UNVERIFIED SECONDARY]`.

### Cyclic Execution Loop: `WAKE` -> `DREAM` -> `TOURNAMENT`
1. **Recovery Dream (Whenever Backlog/Bloat Trips Backstops):** Lock external web discovery (Owner `inbox/` uploads always bypass as `TIER A`), run cheap metadata triage (`TIER A / B / C`), mark `TIER C` `triaged_skip`, fold `TIER B` micro-notes into canonical hubs, move `TIER C`/merged micro-files to `kb/archive/`, collapse per-source gaps into `kb/open_questions/_backlog.md`, refresh `kb/hypotheses.md` and `notes/CURRENT_SYNTHESIS.md`, verify (`0` errors), and reindex before unlocking `Wake`.
2. **`WAKE` Sprint:** Run targeted discovery driven by `notes/CURRENT_SYNTHESIS.md` and `kb/open_questions/_backlog.md`, apply `Triage-Before-Extract` (`TIER C` -> `triaged_skip`), run parallel `Extractors` -> `Resolvers` -> topic-partitioned `Analyzers` updating existing canonical hubs, and stop once ~20–40 `TIER A` sources are harvested or any `W10` backstop trips.
3. **`DREAM` & `TOURNAMENT` Cycle (Two-Phase Mandatory Consolidation & Synthesis):**
   - **Phase 1 — Hygiene & Compression (`Organizer` under `.local/organizer.lock`):** Fold redundant micro-notes into canonical hubs (`<= 60` active `kb/mechanisms/*.md`), enforce `## Current picture` headers, sweep stubs, deduplicate `cites_same_primary_as`, and execute **2-Sprint Safe-Aging Expiry** (exploratory notes surviving 2 full `Wake → Dream` sprints without earning a `Core Spine`/`Contender` citation or hub fold move to `kb/archive/`).
   - **Phase 2 — Cross-Domain Synthesis & Hypothesis Tournament (Chief Coordinator × Stateless Managed Codex Astra Referee — `#synthesis`, 3-step anti-anchoring loop):** (1) Launch a fresh, stateless managed Codex Astra worker (`MRMAK_CODEX_CLI`, `gpt-6.3-astra:high`) to read the updated KB *blind* (forbidden from reading `notes/dream-N-gemini.md`) and write `notes/dream-N-codex.md` surfacing 2–3 unifying cross-domain mechanisms while the Chief Coordinator independently writes `notes/dream-N-gemini.md`; both post pointer-only `[SEALED]` SHA-256 notices in `#synthesis` (zero inline summary before both seal); (2) after both seal, each reviews the other's take and posts one combined reply with the strongest counterargument/missing test plus 1–2 **recombined** hypotheses neither generated alone; (3) Chief Coordinator adjudicates into `kb/hypotheses.md` on the **5-Axis Tournament Rubric** (keeping `Established Baseline Facts` observation-only) and refreshes `notes/CURRENT_SYNTHESIS.md`. Evaluate each search branch on **Evidence Yield × Intellectual Impact**: kill or narrow any branch `< 40%` yield *unless* the opposing Codex referee confirms a verified source from it created, overturned, or materially re-ranked a `Core Spine`/`Contender` hypothesis.
   - **Refresh Living State & Reindex:** Update `notes/CURRENT_SYNTHESIS.md`, `kb/open_questions/_backlog.md` (`<= 30`), `kb/escalations.md`, and `kb/_index.md` (`<= 200` lines); run `tools/verify_citations.py` (`0` errors) and `bm reindex`.

---

## W6. Verification, Circular-Citation & Metric Reconciliation

1. **Tier 0 — Deterministic Citation & Quote Linter (`tools/verify_citations.py`, `0` tokens):** Checks every `[SRC-xxxx, p. N]` across `kb/` (excluding `kb/archive/` by default) and `deliverables/` against `raw/sources.jsonl` and `raw/md/` for ID validity, non-empty page bounds, and normalized verbatim quote substrings.
2. **Tier 1 — Circular-Citation Deduplication:** Secondary echoes get tagged `cites_same_primary_as` (and queued in `_backlog.md` until the upstream primary is archived) so **one primary origin is counted strictly once**.
3. **Tier 2 — Cross-Family Adversarial Refereeing (`Gemini Neon` Chief <-> Stateless `Codex Astra` Referee):** Load-bearing mechanism updates, `Core Spine` hypotheses in `kb/hypotheses.md`, and `escalations.md` items authored under Gemini are audited by a fresh, stateless managed **Codex Astra** referee (`MRMAK_CODEX_CLI`, `gpt-6.3-astra:medium/high`, or `gpt-6.2-sol:high` for lighter checks; conversely, Codex-authored hubs are audited by Gemini Neon) for *(a) citation widening / out-of-regime application*, *(b) unit/denominator mismatches*, and *(c) hidden shared primaries* (capped at `1 challenge -> 1 fix or explicit CONFLICT: fork` for factual disputes).

---

## W7. Coordinator & Subagent Division of Labor

- **Vertical Model Tiering:**
  - *Tier 0 (`Python`, $0):* Ingestion, X wrapper, batch manifest slicing & backstop enforcement, stub sweeping, citation linting.
  - *Tier 1 (Observable Managed Workhorses — Mr. Mak Gemini Helium/Neon via `MRMAK_GEMINI_CLI` and Mr. Mak Codex Luna/Sol/Astra via `MRMAK_CODEX_CLI`):* All triage, `Extractor`, `Resolver`, `Analyzer`, `Organizer`, `W4` visual PDF slicing (Neon), and stateless `W6`/`W9`/Dream cross-family referee runs (`Astra`); write directly to disk, return `<15`-line path summaries, use `bm.exe tool` CLI only (never spawn persistent stdio ONNX MCP servers). Temporary workers may post on `#ops-reviews` / `#synthesis` only when explicitly instructed on their own temporary identity, and must never advance or acknowledge the coordinator's activity cursor.
  - *Tier 2 (Sole Chief Coordinator — Antigravity / Gemini Neon):* Continuous loop ownership (`AUTONOMOUS_LOOP` hard invariant), decomposition, Dream/Tournament adjudication (`kb/hypotheses.md`, `notes/CURRENT_SYNTHESIS.md`), `DECISIONS.md` curation, `#general` executive briefings, and final drafting. Offload heavy PDF/log reads to workers to keep the coordinator context lean.
- **Delegation & Observability Rules:**
  - **Quota-optimal model routing:**
    - *Structured / mechanical 5-h workhorses:* **Gemini Helium** (`gemini-helium-medium/high` via `MRMAK_GEMINI_CLI`; skip Hydrogen while Helium is available) for `Triage-Before-Extract`, clean text-layer `Extractor` passes (verified deterministically by `verify_citations.py`), and `Organizer` / stub-sweep chores. Stretches the shared 5-hour Gemini quota.
    - *Discovery, hub folding & `W4` visual PDFs:* **Gemini Neon** (`gemini-4-neon-low/medium/high/xhigh` via `& $env:MRMAK_GEMINI_NODE $env:MRMAK_GEMINI_CLI`; **never Carbon** without explicit Owner approval). Handles open-ended epistemic discovery, multi-source hub `Analyzer` folding, and multimodal visual PDF slices.
    - *Secondary / quantitative / 5-h overflow workhorses:* **Codex Luna & Sol** (`gpt-6-luna:low/medium`, `gpt-6.2-sol:low/medium` via `& $env:MRMAK_CODEX_NODE $env:MRMAK_CODEX_CLI`). Handles Python/denominator/table/institutional tasks and seamlessly absorbs overflow if Gemini approaches a 5-h cooldown.
    - *High-stakes stateless adversarial referee:* **Codex Astra** (`gpt-6.3-astra:medium/high` via `MRMAK_CODEX_CLI`) strictly for Phase-2 Dream blind anti-anchoring counter-takes & recombinations, Core Spine W6 audits, and W9 proposal GAN stress-tests (~2–3 focused calls per Dream cycle; never bulk harvesting).
    - Always verify available model IDs via `models` before launching a wave; if unavailable, report the blocker without switching providers.
  - **No hidden internal workers:** Never use `invoke_subagent`, `run_workflow`, or `swarm` in Antigravity.
  - **Strictly Depth-1 Worker Trees:** `Chief Coordinator Tab -> Managed Leaf Worker -> Disk`. No Depth-2+ nested delegation.
  - **Global Organizer Mutex:** `.local/organizer.lock` guarantees at most one `Organizer` + `bm reindex` runs at a time.

---

## W8. Forum (`msgboard`) Coordination, Channel Routing & Wakeup Discipline

Aligned with Blackboard-on-disk + thin pointer-only Signaling Bus discipline:
- **3-Channel Function Split & Pointer-Only Posts:** Keep durable evidence on disk (`kb/`, `notes/`) and post concise 3–8 line pointers only:
  - **`#general` (Owner Executive Feed):** End-of-Sprint/Dream briefings by the Chief Coordinator answering 5 questions (*what we learned new; what we changed our minds about; most consequential emerging proposition; what remains dangerously uncertain; what requires Owner judgment*). Operational counts stay in `#general`'s Channel Doc.
  - **`#synthesis` (Dream Debates & `[PIVOT]`s):** Phase-2 3-step anti-anchoring/recombination Dream threads (Chief Coordinator + stateless Codex Astra referee posting on its temporary identity, 1 fresh thread per Dream cycle), `W9` proposal stress-tests, and high-signal `[PIVOT]` logs.
  - **`#ops-reviews` (Disposable Plumbing & `W6` Threads):** Sprint kickoff/closeout logs, `inbox/` intake records, and `[VERIFIED]`/`[CHALLENGE]` W6 factual checks posted by managed Codex Astra/Sol referees (1 fresh thread per Sprint/Round).
- **Single-Writer Coordinator Dispatch:** The sole Chief Coordinator manages batch dispatch state (`.local/batches.json`, mirrored read-only in `#general`'s Channel Doc) and owns all Board cursors.
- **Admin-Wake & Pause Override:** Check `GET /v1/mrmak` on wake; update live checklists in place via `c.set_progress`; use `c.react` for silent ACKs. An Owner `Tasks` response triggers only single-item intake/disposition. An explicit Owner pause/stop overrides all subsequent automated notifications until resumed.

---

## W9. Baseline Audit & Proposal Stress-Testing (GAN Generator–Evaluator Loop)

- Map existing baseline constraints/instruments empirically against observed trajectories (`kb/baselines/`).
- Run **3–5 Generator–Evaluator cycles** pairing the Chief Coordinator (Generator) against fresh, stateless **Codex Astra** adversarial evaluators (`MRMAK_CODEX_CLI`, `gpt-6.3-astra:high`) on candidate proposals (`kb/proposals/<slug>-v1..vN.md`), weighting non-obvious leverage & compounding higher than generic tropes, forcing explicit `Refine vs. Scrap/Pivot` choices, preserving every `v1..vN` snapshot on disk, and running concrete actor walkthroughs against `kb/metrics/` cycle times.

---

## W10. Quota Management, Exception Backstops & Interruption Recovery

- **Atomic Batch Ledger (`.local/batches.json` via `tools/batch_manifest.py`):** Enforces `FileLock`, `45-min` stale-lease auto-unlock, and disk read-back verification before flipping `pending -> in_progress -> extracted -> analyzed` (or `triaged_skip` for `TIER C` items).
- **Permanent Mechanical Exception Backstops (`tools/batch_manifest.py status`):**
  1. **WIP & Fragmentation Discovery Lock:** Whenever `pending + extracted > 40` **OR** `active kb/mechanisms/*.md > 60` **OR** `active kb/open_questions/*.md > 35`, `status` raises **`[BACKSTOP: DISCOVERY LOCKED — RUN TRIAGE/DREAM]`**. External web discovery stops until consolidation clears all three caps *(Owner `inbox/` uploads always bypass as `TIER A`)*.
  2. **`Triage-Before-Extract` Gate:** Screen newly archived items before deep extraction; mark `TIER C` `triaged_skip`.
  3. **2-Sprint Safe-Aging TTL:** Unreferenced exploratory micro-notes quarantine to `kb/archive/` after 2 full `Wake → Dream` sprints.
  4. **Impact-Adjusted Branch-Yield Kill Switch (`< 40%`):** Kill or narrow any search track under `< 40%` `TIER A` yield unless the opposing Codex referee confirms a verified source from it materially shifted a `Core Spine`/`Contender` hypothesis.
  5. **Open-Question Cap:** One ranked `kb/open_questions/_backlog.md` (`<= 30` active items), never per-source gap files.
- **Proactive Clean Context Rotation (`~55–60%` Dream-Boundary Window):** Keep coordinator context lean via strict subagent isolation (heavy PDFs/logs stay in worker contexts returning `<15`-line summaries), and compact/rotate strictly at clean Dream boundaries around `~55–60%` after syncing `notes/CURRENT_SYNTHESIS.md`, `kb/hypotheses.md`, `kb/_index.md`, `kb/DECISIONS.md`, and `#general` Channel Doc.
- **Empty-Queue & Rolling Quota Resilience:** When the backlog drains, mine `kb/hypotheses.md`, `kb/open_questions/_backlog.md`, and `kb/escalations.md` for deeper `Wake` waves—never pivot autonomously to `deliverables/`. If Neon approaches a 5-hour rolling cooldown, seamlessly overflow workhorse batches to Codex Luna/Sol while holding heavy synthesis cleanly.

---

## W11. Multi-Tier Deliverable Drafting & Traceability (Owner-Gated)

1. **Owner Pre-Draft Gate:** Present a 2-page Thesis & Proposal Skeleton (derived from `notes/CURRENT_SYNTHESIS.md`, `kb/hypotheses.md`, `v1..vN` options, and open `PENDING_TASTE` items) once the Owner unlocks Drafting.
2. **Read-Only Wiki Attach & Carry-Through `[SRC-xxxx, p. N]`:** Draft against read-only `kb/` + `raw/md/`, keeping `[SRC-xxxx, p. N]` inline; pass `tools/verify_citations.py` and a fresh stateless cross-family Codex Astra entailment/anti-slop review before iterative co-drafting with the Owner.

---

## W12. Decision, Taste & Assumption Tracking (`kb/DECISIONS.md`)

Separate four states in `kb/DECISIONS.md`: `LOCKED` (immutable Owner rules), `OWNER_HYPOTHESIS` (early provisional Owner premises treated as ordinary testable entries in `kb/hypotheses.md` and challenged freely if contradicted), `AGENT_ASSUMED` (logged autonomous operational calls), and `PENDING_TASTE` (mirrored to Owner `Tasks` via `put_task`).

---

## W13. Source Credibility & "Anti-Slop" Epistemic Calibration

1. **Lag-Aware Tiers:** `T1_OFFICIAL_EMPIRICAL` (note collection lag), `T2_PREPRINT_LAB_POLICY` (first-class when technically/quantitatively specific with accountable authorship; discount self-serving PR), `T3_FAST_SIGNAL` (discovery leads / labeled leading indicators only).
2. **Ban Global Absence Claims:** Record *"Not found in `[searched scope]`"*, never *"Nobody does X."*
3. **Temporal Supersession vs. True `CONFLICT:`:** Close older same-basis figures with `valid_to`; keep genuine `CONFLICT:` forks sharp with verbatim confidence intervals.
4. **Anti-Slop Referee Discipline:** Ban uncertainty nihilism and cowardly prose hedges; embed 1 concrete fail/pass contrast pair in Referee instructions and require `exact file/locator + specific failure + concrete fix condition`.
