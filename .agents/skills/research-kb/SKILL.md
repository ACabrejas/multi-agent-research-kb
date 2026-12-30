---
name: research-kb
description: Search, write, link or verify evidence notes in the local Basic Memory project.
---

Read `kb/_schema.md` first before writing or editing any file in `kb/`. Follow `WORKFLOW_SPEC.md` (`W5`, `W6`, `W10`, `W12`, `W13`).

## 1. Local Basic Memory & Helper Scripts

The Chief Coordinator may use MCP tools interactively (always pass `project="research-kb-template"`, updated automatically by `tools/init_project.py --project <slug>`).
**Parallel burst workers (managed Mr. Mak Gemini Helium/Neon jobs via `MRMAK_GEMINI_CLI` and managed Mr. Mak Codex Luna/Sol/Astra jobs via `MRMAK_CODEX_CLI`) MUST use short-lived `bm.exe tool` CLI calls and direct disk writes—never spawn persistent stdio MCP/ONNX servers.** Temporary Mr. Mak workers may post on `#ops-reviews` / `#synthesis` only when explicitly instructed and must never touch the coordinator's activity cursor.

PowerShell from project root:

```powershell
$py = '.local\venv\Scripts\python.exe'
$bm = "$HOME\.local\bin\bm.exe"

# Hybrid search & read via Basic Memory CLI (paths omit 'kb/' prefix)
& $bm tool search "target query" --mode hybrid --project research-kb-template --local --compact --json
& $bm tool read sources/SRC-0001-example.md --project research-kb-template --local

# Batch manifest, triage-skip & backstop health check (.local/batches.json under FileLock, 45-min auto-unlock)
& $py tools/batch_manifest.py sync
& $py tools/batch_manifest.py next --claim --owner $env:MSGBOARD_HANDLE
& $py tools/batch_manifest.py complete SRC-0001 --stage extracted --owner $env:MSGBOARD_HANDLE
& $py tools/batch_manifest.py complete SRC-9999 --stage triaged_skip --owner $env:MSGBOARD_HANDLE --reason "TIER C: off-topic"
& $py tools/batch_manifest.py status --markdown   # Prints [BACKSTOP: DISCOVERY LOCKED] if caps trip!

# Tier-0 deterministic citation & verbatim quote verification (0 LLM tokens; skips kb/archive/ by default)
& $py tools/verify_citations.py
& $py tools/verify_citations.py kb/sources/SRC-0001-example.md

# Single-writer Organizer reindex & stub sweep (ONLY under .local/organizer.lock)
& $py tools/batch_manifest.py sweep-stubs --apply
& $bm reindex -p research-kb-template
```

## 2. Directory Layout & Native `basic-memory` Grammar (`kb/_schema.md`)

- **Root Control & Living Synthesis Files:** `kb/_schema.md` (read-only contract), `kb/_index.md` (`<= 200` lines), `kb/hypotheses.md` (emergent hypothesis tournament pool), `notes/CURRENT_SYNTHESIS.md` (living 1–2p executive state), `kb/escalations.md`, `kb/DECISIONS.md`, `kb/SKILL.md`, `kb/open_questions/_backlog.md` (`<= 30` active items), and `kb/archive/` (quarantined `TIER C` / folded `TIER B` / expired 2-sprint notes, excluded from Basic Memory 1.1 via paired-negation rules in `kb/.gitignore`).
- **Collision-Free Single-Writer Per-Source Files (`Extractor` output for `TIER A` sources only, after `Triage-Before-Extract`):**
  1. `kb/sources/<SRC-id>-<slug>.md` — Frontmatter (`title`, `type: source-note`, `source_ids`, `maturity_tier`, `date`, `tags`, `aliases`), `## Observations` (`- [evidence | metric | caveat | scenario] "Verbatim quote" [SRC-xxxx, p. N] Scope/caveat. [checked]`), and `## Relations` (`- <supports | contradicts | qualifies | operationalizes | cites_same_primary_as> [[Target]] (valid_from=..., valid_to=..., [SRC-xxxx, p. N])`).
  2. `kb/metrics/<SRC-id>.md` — 5-column pipe rows: `- <metric> | <value & unit> | <basis/denominator/population> | <period> | [SRC-xxxx, p. N]`. **Never merge figures with different denominators.**
  3. **No per-source `kb/open_questions/<SRC-id>.md` spam:** Append only genuinely hypothesis-decisive gaps into `kb/open_questions/_backlog.md` (`<= 30` active items).
- **Topic-Partitioned Cross-Source Hub Nodes (`Analyzer` output — strictly 1 writer per hub file at a time):**
  - `kb/mechanisms/` (**capped at `<= 60` active canonical hubs**—always fold into existing hubs before creating new files), `kb/baselines/`, `kb/proposals/<slug>-v1..vN.md`, `kb/entities/`, plus chart renders in `kb/assets/figures/`.
  - Hub files `> 8,000` chars MUST open after YAML frontmatter with `## Current picture` (`<= 30` lines). Tag assertions `[OBSERVED: SRC-xxxx, p. N]`, `[INFERENCE: ...]`, `[PROPOSAL vN]`, or `[PRIMARY PENDING — UNVERIFIED SECONDARY]`.

## 3. Workhorse Role Execution Rules (`W5` / `W10`)

1. **`Triage-Before-Extract` Gate (`TIER A / B / C`):** Before deep extraction, screen newly archived metadata/headers (Owner `inbox/` uploads always default `TIER A`). Mark `TIER C` off-topic items `triaged_skip` immediately (`0` extraction or W6 waste). Check `tools/batch_manifest.py status`—if `[BACKSTOP: DISCOVERY LOCKED]` is active, run `RECOVERY_DREAM` / `DREAM` consolidation before any new web discovery.
2. **`Extractor` (Workhorse, ~120 KB batch):** Extract `TIER A` sources *blind* to downstream proposals (prevents citation widening). For `>120 KB` compendiums (`large_single_doc: true`), slice relevant sections via TOC/keyword scan (`W4`). Write `kb/sources/` and `kb/metrics/`, run `tools/verify_citations.py` on touched files, and return `<15` lines of file paths + headline findings.
3. **`Resolver` (Workhorse + Web/X):** Resolve top `kb/open_questions/_backlog.md` entries and `[[redlinks]]` across existing `kb/`/`raw/` first, then targeted web/X primary fetches (`ingest_source.py` / `search_x.py`), or mark gated primaries `CONFIRMED UNRESOLVABLE` for `W3` Owner `put_task` escalation.
4. **`Analyzer` (Workhorse, 1 non-overlapping hub target per worker):** Cross-check `sources/` and `metrics/` against `raw/md/`, close superseded same-basis metrics with `valid_to`, preserve true `CONFLICT:` forks sharply with verbatim error bars, fold findings into existing canonical hub node(s), and append high-impact collisions to `kb/escalations.md`.
5. **`Organizer` / `Dream` Consolidator (Single-writer under `.local/organizer.lock`):** Fold duplicate/micro-hub slugs into canonical hubs (`<= 60` active `kb/mechanisms/`), quarantine `TIER C`/merged `TIER B`/2-sprint-expired exploratory notes to `kb/archive/`, keep `kb/.gitignore` archive rules intact, group `cites_same_primary_as` echoes so each primary is counted once, enforce `## Current picture` headers, rank `kb/escalations.md`, update `kb/_index.md` (`<= 200` lines), verify via `verify_citations.py`, and run `bm reindex -p research-kb-template`.

## 4. Anti-Slop & Referee Calibration (`W6` / `W13`)

- Ban "uncertainty nihilism": never water down bounded empirical findings with cowardly prose hedges (*"may potentially"*); challenge only with contradicting data, circular primaries, citation widening, or sharper regime bounds, always specifying `exact file/locator + specific failure + concrete fix condition`.
- **Calibration contrast pair:**
  - *FAIL (Generic slop):* *"Establish a cross-stakeholder working group and best-practice observatory to monitor emerging bottlenecks."*
  - *PASS (Mechanism-grounded claim/proposal):* *"Because downstream verification cycle times [X months, SRC-xxxx, p. N] exceed upstream capability doubling times [Y months, SRC-yyyy, p. M], static certification specifications fail before deployment; decouple hardware qualification from software updates via versioned reference benchmark harnesses."*
