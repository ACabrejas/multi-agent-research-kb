---
title: Decision, Taste & Hypothesis Register
type: decisions
date: '2026-12-30'
---

# Project Decisions, Owner Hypotheses & Taste Register (`kb/DECISIONS.md`)

Maintained by Chief Coordinators (`W12`). Agents must NEVER override `LOCKED` items, MUST empirically test and challenge `OWNER_HYPOTHESIS` items when evidence contradicts them, must log autonomous scoping assumptions under `AGENT_ASSUMED`, and must mirror `PENDING_TASTE` items to the Owner's `msgboard` `Tasks` queue (`Client.put_task`).

## 1. `LOCKED` (Confirmed Owner Rules & Mandate — Immutable to Agents)
- **L-01 (`NO_PREMATURE_DRAFTING`):** Target dates are soft planning milestones, NEVER autonomous phase triggers. Agents are strictly forbidden from declaring research complete or writing prose in `deliverables/` until the Owner explicitly unlocks Drafting.
- **L-02 (Bottom-Up Empirical Grounding & Primary-Hop Rule):** Build bottom-up from primary observables, datasets, benchmarks, and technical specs—follow outbound links 1 hop upstream to open primaries before archiving.
- **L-03 (Budget & Security Boundaries):** $0 paid external API calls (CLI subscriptions + local Python/SQLite only). Never bypass CAPTCHAs, anti-bot challenges, or paywalls (`W3` `put_task` escalation instead). Never edit/delete `raw/` files or leak tokens/cookies.

## 2. `OWNER_HYPOTHESIS` (Provisional Premises — Test Empirically & Challenge if Contradicted)
- *(Seed initial working hypotheses here prior to Wave 1)*

## 3. `AGENT_ASSUMED` (Non-Blocking Operational Calls Logged for Owner Audit)
- *(Logged autonomously mid-run for Owner check-in review)*

## 4. `PENDING_TASTE` (High-Leverage Strategic Forks Escalated to Owner `Tasks`)
- *(Mirrored via `Client.put_task` as trade-offs emerge)*
