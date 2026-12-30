# Multi-agent deep research

**A framework for running a research programme with AI agents, from the first question to a decision paper that can withstand scrutiny.** One coordinator directs parallel investigations, brings the findings together and asks fresh reviewers from another model family to challenge consequential claims. The project owner sets the mandate and decides when to draft.

Use it when an investigation spans many documents and sessions, the sources disagree, or a recommendation depends on assumptions you need to test. The team can produce a short decision paper, a detailed analytical report and a reference annex. The team should be able to trace each conclusion back to the underlying evidence.

[See the method](#from-a-question-to-a-recommendation) · [Try a worked example](#try-one-source) · [Set up a project](#start-a-project) · [Run a team](#run-a-research-team)

## From a question to a recommendation

Imagine a transit authority asks **“Should we expand a pilot bus service to ten more routes?”** Three reports say ridership rose 20%. Here’s how the investigation could change the decision.

| Research step | What the team does | What changes in the example |
| --- | --- | --- |
| Frame the decision | Separate fixed constraints from hypotheses the owner wants tested. Agree on what would change the recommendation. | The authority wants to reach more people. Its working hypothesis is that the pilot attracted new riders. |
| Trace the evidence | Follow reports back to original datasets, record the measurement and count each primary source once. | All three reports cite the same spreadsheet. There is one observation of growth. |
| Test explanations | Compare definitions, time periods and populations. Send gaps back for targeted research. | The spreadsheet counts boardings. A new transfer requirement could raise boardings even if the same people travel. |
| Challenge the conclusion | An independent reviewer checks the exact source behind a consequential claim and specifies what would resolve the objection. | The reviewer asks for unique rider counts, the date of the transfer change and a comparison route. |
| Stress-test the options | Compare proposals with current practice, retain each version and test what would happen under competing explanations. | The team weighs immediate expansion against a smaller trial that measures unique riders before committing to all ten routes. |

The most useful result of a research round may be **a better question**. Here, finding a fourth report about the same spreadsheet adds little. Finding a dataset that distinguishes transfers from new riders could change the decision.

The [research protocol](WORKFLOW_SPEC.md) keeps discovery open throughout the investigation. It distinguishes observations, inferences and proposals, preserves unresolved conflicts, and calls for three to five rounds of proposal review. **Only the owner can unlock drafting.** An empty queue or a deadline cannot trigger it.

## How the team works

| Who | Responsibility |
| --- | --- |
| Project owner | Sets the question, audience, constraints and budget. Resolves strategic choices and authorizes drafting. |
| Research coordinator | Owns the research question across sessions, assigns batches, synthesizes findings and decides which gaps warrant another round. |
| Independent reviewers | Start a fresh job for each review. Check claims against primary sources, propose rival explanations and specify what evidence would change the verdict. |
| Temporary workers | Extract evidence, resolve gaps, compare sources and maintain the index. They write to assigned files and return short summaries. Workers cannot delegate further. |
| Local Python tools | Archive sources, track assignments and check page references and quotations. Researchers judge whether the evidence actually supports the conclusion. |

The **shared Markdown wiki** gives the team continuity across sessions. A new reviewer can start with the [index](kb/_index.md), inspect a disputed finding in [escalations](kb/escalations.md), then follow a citation such as `[SRC-0001, p. 12]` to the archived page. The [decision register](kb/DECISIONS.md) keeps the owner’s hypotheses separate from established findings.

## How the components fit together

```text
                       Project owner
                             |
                    Research coordinator  <-->  Project Board
                     /                \
           Parallel researchers    On-demand reviewers
                     \                /
                      Shared checkout
                 raw/       kb/       deliverables/
               sources    analysis    authorized drafts
                             |
                     Basic Memory search
```

- **Orchestration.** The full workflow was developed in a customized fork of [Mr. Mak Workspace](https://github.com/witnesstodark/mr-mak-workspace). The fork manages CLI sessions, worker visibility, Board identities and automatic wakeups. You bring your own signed-in agent tools, such as Codex and Antigravity.
- **Coordination.** The coordinator tracks assignments, review outcomes and decisions through [Hugging Face’s msgboard](https://github.com/huggingface/msgboard). The included [Board helper](tools/board_delta.py) calls the custom gateway’s `/v1/mrmak` endpoint. A standalone msgboard server needs an adapter for this helper.
- **Research and retrieval.** This repository supplies the protocol, agent instructions, note formats and Python tools. [Basic Memory](https://github.com/basicmachines-co/basic-memory) by Basic Machines indexes the Markdown files for local search. You can use the archive, batch ledger, citation checks and notes independently of Workspace and Basic Memory.

Installing the repository starts no agents. The workflow rules out paid external API calls. Agent work still consumes CLI subscription quota.

## Research methods and credits

**Direct adaptation.** [Anthropic’s Knowledge Wiki quickstart](https://github.com/anthropics/claude-quickstarts/tree/main/managed-agents/knowledge-wiki) is the source of the four research roles credited in section W5. The Extractor records what each document says, the Resolver pursues missing evidence, the Analyzer compares findings, and the Organizer maintains links and navigation. Here those roles work in a local directory with an append-only archive and a shared assignment ledger.

**Related work from frontier labs.** These public designs offer useful comparisons. The implementations here run through the tools described above.

| Published approach | How this project applies a similar idea |
| --- | --- |
| [Anthropic — multi-agent research](https://www.anthropic.com/engineering/multi-agent-research-system) | Distribute independent searches across workers. Return short findings and file paths so the coordinator can focus on synthesis. |
| [OpenAI — Deep Research](https://openai.com/index/introducing-deep-research/) | Make the research behind a conclusion inspectable. Here readers can check an archived page, rerun a quote check and examine the reviewer’s objection. |
| [Google DeepMind — Co-Scientist](https://deepmind.google/blog/co-scientist-a-multi-agent-ai-partner-to-accelerate-research/) | Generate, critique and revise hypotheses. This workflow extends that pattern to strategic proposals, with competing versions and explicit reasons to revise or abandon them. |

## Try one source

Try the evidence check behind the transit example. You’ll archive the spreadsheet, write a finding and see what the verifier can catch. No agent accounts, Board or API keys are needed.

Use **PowerShell**, [uv](https://docs.astral.sh/uv/) and a **disposable clone**. The example creates synthetic evidence in an append-only archive. Start your actual project in a separate clean copy.

```powershell
git clone https://github.com/ACabrejas/multi-agent-research-kb.git kb-demo
Set-Location kb-demo
uv venv --python 3.12 .local\venv
uv pip install --python .local\venv\Scripts\python.exe filelock httpx
```

### 1. Archive a small dataset and claim it

```powershell
$py = '.local\venv\Scripts\python.exe'
@'
route,measure,before,after
A,average weekday boardings,100,120
'@ | Set-Content inbox\sample.csv -Encoding ascii

& $py tools\ingest_source.py inbox\sample.csv --title "Synthetic transit counts"
& $py tools\batch_manifest.py next --claim --owner demo --max-sources 1
Get-Content raw\md\SRC-0001.md
```

The importer saves the original under `raw/csv/`, the converted text under `raw/md/` and a record in `raw/sources.jsonl`. In a fresh clone, ingestion returns `SRC-0001` and `"created": true`. The next command assigns it to `demo`. Look for the page marker above the CSV in the Markdown copy. That is where the page number in the citation comes from.

### 2. Record one observation and check it

This is the part an Extractor would normally do. The note records the measured quantity and the limits of the evidence. A rise in boardings alone cannot tell us whether the pilot caused it.

```powershell
@'
---
title: Route A sample counts
type: source-note
source_ids: [SRC-0001]
maturity_tier: T3_FAST_SIGNAL
date: '2026-12-30'
tags: [demo]
aliases: []
---

## Observations
- [metric] Route A went from 100 to 120 "average weekday boardings" [SRC-0001, p. 1]. Synthetic data. No dates or control route supplied. [checked]

## Relations
'@ | Set-Content kb\sources\SRC-0001-route-a.md -Encoding ascii

& $py tools\verify_citations.py
if ($LASTEXITCODE -ne 0) { throw 'Fix the citation before continuing.' }
& $py tools\batch_manifest.py complete SRC-0001 --stage extracted --owner demo
& $py tools\batch_manifest.py status --markdown
```

You should see **one locator, one quote, zero errors** and **one extracted source**. Try changing `weekday` to `weekend` in the note and running the verifier again. It should flag the line. Restore the note afterward and leave the archive alone.

The verifier checks recognized source IDs, page ranges, nonempty page text and eligible quotes on cited lines. It can miss uncited claims, wrong numbers outside quotes and faulty reasoning. **Try replacing 120 with 150 while leaving the quote intact.** The verifier still passes because the quote matches. This is why a second reviewer must check the numbers and the conclusion. Restore the original note when you finish.

## Start a project

In a fresh copy, set the objective in [AGENTS.md](AGENTS.md). Name the decision, the audience, the scope and the intended output. In [kb/DECISIONS.md](kb/DECISIONS.md), separate constraints the team must respect from hypotheses it should try to disprove.

### Install the full toolset

Run from the repository root with Git on your PATH. The dependency list pins `msgboard` to a Git commit.

```powershell
uv venv --python 3.12 .local\venv
$py = '.local\venv\Scripts\python.exe'
uv pip install --python $py -r tools\requirements.txt
& $py -m unittest discover -s tools
& $py tools\verify_citations.py
```

An empty project can pass with zero citations. The bundled unit tests exercise the Board helper with mocked requests. Neither check contacts a live agent.

### Add real evidence

Put a searchable PDF in `inbox/` and replace the example filename below. You can also pass a public URL. For a downloaded copy, add `--url` with its public source address to preserve provenance.

```powershell
& $py tools\ingest_source.py inbox\report.pdf --title "Pilot evaluation"
& $py tools\batch_manifest.py next
```

`next` previews a batch. Add `--claim --owner HANDLE` when assigning it. The default batch targets eight sources or 120 KiB of converted text. A single larger document can occupy a batch by itself. A lease expires after 45 minutes and becomes available again on a subsequent sync.

The importer also accepts HTML and small CSV, TSV and JSON datasets up to 5 MiB. Check the original for charts and truncated previews. For PDFs without readable text, supply a searchable copy. See the [source ingestion guide](.agents/skills/source-ingest/SKILL.md) for visual checks, X threads, bookmark exports and optional X search.

### Enable local search

Basic Memory indexes `kb/`. You can read and verify the Markdown files without it. To use search and the agent integrations, choose a unique project name before running the initializer.

```powershell
uv tool install basic-memory
& $py tools\init_project.py --project transit-review
& "$HOME\.local\bin\bm.exe" project list
```

Confirm that the project points to this copy’s `kb/` folder. The initializer looks for the executables in `~/.local/bin` and can print `ok` even if registration was skipped or failed. It writes local MCP configurations, updates the Antigravity plugin descriptor and replaces the template project name in the research skill. Review existing settings before running it. See [the search and indexing guide](.agents/skills/research-kb/SKILL.md) for queries and reindexing.

## Run a research team

The default setup uses **one persistent Antigravity Chief Coordinator running Gemini Neon** (Option 1). The coordinator delegates structured triage, text-layer extraction, and Organizer chores to fast **Gemini Helium** workers, open-ended discovery, hub folding, and visual PDF work to **Gemini Neon** workers, quantitative/institutional overflow to **Codex Luna & Sol** workhorses, and high-stakes adversarial checks (`W6` Core Spine audits, `W9` proposal stress-tests, and Phase-2 Dream blind anti-anchoring counter-takes) to fresh, stateless **Codex Astra** reviewers. Each worker gets one assignment and returns its result directly so the coordinator can continue continuously across `Wake → Dream → Tournament` cycles.

1. **Connect the coordinator.** In Mr. Mak Workspace, open an Antigravity chat in the project group with this checkout as its working folder. Follow the [Board guide](.agents/skills/msgboard/SKILL.md) to check the mode and handle.
2. **Start small.** The coordinator claims a batch in the ledger, screens newly archived sources (`Triage-Before-Extract`), and assigns separate files to managed Gemini Neon (or Codex Luna/Sol) workers. Keep one writer per topic page and one Organizer at a time. Workers return paths and findings without delegating further.
3. **Challenge the result.** Give a fresh stateless Codex Astra reviewer the evidence and a question. For an independent Phase-2 Dream interpretation, seal both takes via SHA-256 pointers before cross-reading. Compare the accounts, check units and populations, adjudicate [kb/hypotheses.md](kb/hypotheses.md), refresh [notes/CURRENT_SYNTHESIS.md](notes/CURRENT_SYNTHESIS.md), and record unresolved disagreements in [kb/escalations.md](kb/escalations.md).
4. **Ask the owner before drafting.** Once approved, draft against the read-only evidence base. Keep page references, rerun the citation verifier and request a fresh stateless review of the claims that drive the recommendation.

On an enabled Board, managed workers can post under temporary identities when instructed (`#ops-reviews`, `#synthesis`). The coordinator owns the activity cursor and collects job results directly. A worker’s Board access expires when its job ends.

**Example research brief for a Neon worker**

> Review the assigned sources on Route A. Extract the before and after counts with page references. Identify any shared primary sources and flag incompatible metrics. Return the note paths and one unresolved question.

**Example independent review brief for a stateless Astra reviewer**

> Read the original Route A data blind to our draft synthesis. What can we infer about the number of people using the service? Identify two explanations compatible with the figures and the smallest additional piece of evidence that would distinguish them.

## Where to look

| Question | Start here |
| --- | --- |
| What does the team currently believe? | [Wiki index](kb/_index.md) and [reader guide](kb/SKILL.md) |
| What does a valid note look like? | [Schema and examples](kb/_schema.md) |
| What is fixed, assumed or open to challenge? | [Decision register](kb/DECISIONS.md) |
| What is still in progress? | `& $py tools\batch_manifest.py status --markdown` |
| Which rules govern evidence, review and drafting? | [Agent instructions](AGENTS.md) and [full workflow](WORKFLOW_SPEC.md) |

**Before sharing a repository**, inspect the manifest, converted text, datasets and generated agent settings. These can contain local paths, private material or content you cannot redistribute. Git ignores several original formats and the local work queue. Back up the full archive separately if you need to reproduce the project elsewhere.
