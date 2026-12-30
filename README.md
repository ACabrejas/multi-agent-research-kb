# `multi-agent-research-kb`

Zero-API-cost, multi-agent deep-research and Knowledge-Wiki harness built for parallel CLI agent swarms (`OpenAI Codex`, `Google Antigravity`, `Claude Code`) coordinating over `huggingface/msgboard` (including Mr. Mak Workspace Boards) and local `basic-memory` (`SQLite FTS` + `fastembed` `sqlite-vec`).

## Key Features

- **Immutable Primary Archive (`raw/` + `tools/ingest_source.py` / `tools/ingest_x.py`):** Content-addressed (`SHA-256` + normalized URL) append-only archiving for PDFs, HTML articles, `<5 MB` `.csv`/`.tsv`/`.json` plot datasets, public X threads, and exported X bookmarks (`tools/x_bookmarks_harvester.js`).
- **Rate-Limited Read-Only X Discovery (`tools/search_x.py`):** Cross-process `FileLock` wrapper (`18–25s` jittered spacing) around `twitter-cli` enforcing read-only subcommands.
- **Collision-Free Knowledge-Wiki (`kb/` + `basic-memory`):** Adapted Anthropic `knowledge-wiki` pipeline (`Extractor -> Resolver -> Analyzer -> Organizer`) paired with native `basic-memory` graph relations (`supports`, `contradicts`, `qualifies`, `cites_same_primary_as`) and topic-partitioned hub updates for `0%` parallel overwrite loss at 1,000–2,000+ sources.
- **Deterministic `0`-Token Verification & Batch Leases:**
  - `tools/verify_citations.py` — Verifies every `[SRC-xxxx, p. N]` ID, page range, non-empty text layer, and verbatim quoted passage against `raw/sources.jsonl` and `raw/md/`.
  - `tools/batch_manifest.py` — Concurrency-safe `.local/batches.json` ledger (`pending -> in_progress -> extracted -> analyzed`) with `~120 KB` batch slicing, `45-min` stale-lease auto-unlock, disk read-back enforcement, and `MOVED TO [[slug]]` stub sweeping.
  - `tools/board_delta.py` — Atomic `msgboard` cursor & wakeup handler.

## Quick Setup (New Research Project)

```powershell
# 1. Install CLI tools once (via uv)
uv tool install basic-memory
uv tool install twitter-cli   # optional, for tools/search_x.py

# 2. Create project venv and install Python dependencies
uv venv .local\venv
uv pip install --python .local\venv\Scripts\python.exe -r tools\requirements.txt

# 3. Register Basic Memory project and generate local MCP configs (.codex/ and .agents/)
.local\venv\Scripts\python.exe tools\init_project.py --project my-research-topic

# 4. Run offline unit & verifier checks
.local\venv\Scripts\python.exe -m unittest discover -s tools
.local\venv\Scripts\python.exe tools\verify_citations.py
```

Define your project scope, locked constraints, and initial hypotheses to test in `kb/DECISIONS.md` and `AGENTS.md`, then launch your Chief Research Coordinators in Autonomous Board mode.
