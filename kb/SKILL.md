---
title: Knowledge-Wiki Reader Guide
type: guide
date: '2026-12-30'
---

# How to Read `kb/` (`kb/SKILL.md`)

1. Start at `notes/CURRENT_SYNTHESIS.md`, `kb/hypotheses.md`, `kb/_index.md` (`## Where to start`), and `kb/escalations.md`—never scan all `kb/sources/` linearly.
2. Check `kb/DECISIONS.md` before framing analysis so `LOCKED` rules hold and `OWNER_HYPOTHESIS` items get tested against evidence.
3. Check `kb/open_questions/_backlog.md` (`<= 30` active items) for the highest-leverage discriminating gaps steering the next `Wake` sprint.
4. On any hub node (`mechanisms/`, `baselines/`, `proposals/`, `entities/`) over 8 KB, read `## Current picture` first (`<= 30` lines) before loading deeper sections.
5. Distinguish provenance tags strictly:
   - `[OBSERVED: SRC-xxxx, p. N]` = reported in archived source `raw/md/SRC-xxxx.md` (or `raw/x/SRC-xxxx.md`).
   - `[INFERENCE: ...]` = cross-source analytical synthesis.
   - `[PROPOSAL vN]` = candidate design snapshot in `kb/proposals/`.
   - `[PRIMARY PENDING — UNVERIFIED SECONDARY]` = awaiting Owner fetch of gated primary (`W3`).
6. Never average across a `CONFLICT:` marker or merge `kb/metrics/` rows that have different denominators/populations.
7. Verify quotes and page context directly in `raw/md/SRC-xxxx.md` (or `raw/pdf/SRC-xxxx.pdf` for charts) before elevating any claim into load-bearing synthesis.
