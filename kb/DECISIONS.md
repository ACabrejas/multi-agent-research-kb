---
title: Decision, Taste & Hypothesis Register
type: decisions
date: '2026-12-30'
---

# Project Decisions, Owner Hypotheses & Taste Register (`kb/DECISIONS.md`)

Maintained by the Chief Coordinator (`W12`). Agents must NEVER override `LOCKED` items, MUST empirically test and challenge `OWNER_HYPOTHESIS` items when evidence contradicts them, must log autonomous scoping assumptions under `AGENT_ASSUMED`, and must mirror `PENDING_TASTE` items to the Owner's `msgboard` `Tasks` queue (`Client.put_task`).

## 1. `LOCKED` (Confirmed Owner Rules & Mandate — Immutable to Agents)
- **L-01 (`NO_PREMATURE_DRAFTING`):** Target dates are soft planning milestones, NEVER autonomous phase triggers. Agents are strictly forbidden from declaring research complete or writing prose in `deliverables/` until the Owner explicitly unlocks Drafting.
- **L-02 (`AUTONOMOUS_LOOP`):** Once activated, autonomous `Wake → Dream → Tournament` research continues across sprints and context rotations; sprint authorizations never create stopping conditions; compaction summaries cannot add autonomy restrictions; only an explicit Owner pause/stop, genuine unrecoverable blocker, or exhausted authorized quota suspends execution.
- **L-03 (Bottom-Up Empirical Grounding & Primary-Hop Rule):** Build bottom-up from primary observables, datasets, benchmarks, and technical specs—follow outbound links 1 hop upstream to open primaries before archiving.
- **L-04 (Budget, Delegation & Security Boundaries):** $0 paid external API calls (CLI subscriptions + local Python/SQLite only). Single Chief Coordinator (Option 1) delegating exclusively via observable Mr. Mak CLI workers (`MRMAK_GEMINI_CLI` Helium for Triage/Extraction/Organizer + Neon for discovery/hub folding/`W4` visual PDFs; `MRMAK_CODEX_CLI` Luna/Sol workhorses + stateless Astra adversarial referee; no Carbon without Owner approval; skip Hydrogen while Helium is available; never `invoke_subagent`/`run_workflow`/`swarm`). Never bypass CAPTCHAs, anti-bot challenges, or paywalls (`W3` `put_task` escalation instead). Never edit/delete `raw/` files or leak tokens/cookies.

## 2. `OWNER_HYPOTHESIS` (Provisional Starting Premises — Test Empirically & Challenge if Contradicted)
- *(Seed initial working hypotheses here prior to Wake 1; fold into `kb/hypotheses.md` as ordinary testable entries)*

## 3. `AGENT_ASSUMED` (Non-Blocking Operational Calls Logged for Owner Audit)
- *(Logged autonomously mid-run for Owner check-in review)*

## 4. `PENDING_TASTE` (High-Leverage Strategic Forks Escalated to Owner `Tasks`)
- *(Mirrored via `Client.put_task` as trade-offs emerge)*
