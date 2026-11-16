# Second brain and agents

A wiki that a model keeps up to date for me, and 14 agents that work from it. This is how I do the PM job every day.

Personal working setup at Onclusive, started in May 2026. The images below are mockups only, drawn in the Onclusive Design System with fictional content. They are not screenshots.

## Problem

Product knowledge goes stale fast. A spec describes the intent on the day it was written, the help centre moves every week, and the decisions sit in threads that nobody reads twice.

The second problem came with the AI tools. A model that writes an epic from an old spec produces a confident document that is wrong, and I had two real cases of this: a metric formula that production had dropped, and a "completed" state that does not exist in the code.

## My role

I designed the structure, wrote the rules, the agents and the skills, and I use it all day. The pattern for the wiki comes from Andrej Karpathy's "LLM wiki" idea: the human chooses the sources, the model compiles and maintains the pages.

## What I built

![Wiki flow](wireframes/01-wiki-flow.svg)

**The wiki.** Sources are never edited. The model compiles them into pages with a citation on every claim, an index and a log (304 entries so far). There are two zones: 42 living pages for projects, decisions and open questions, and 71 reference pages of product knowledge that are rebuilt from 6 help centres (about 1,060 articles) every week. Living pages can link to the reference, never the other way, so I can rebuild the reference zone at any time.

**The agents and skills.** 14 agents, each with one job, and a few skills that run a fixed workflow.

![Agent map](wireframes/04-agent-map.svg)

**The epic review.** This is the one I would show first. Before a design handover or a sprint, one skill takes the live epic, the design frames and the production code, and starts two read-only reviewers in parallel. It then cross-checks the two reports and writes one list of findings by severity, where each finding cites both sides.

![Epic review](wireframes/02-epic-review.svg)

It started when a dev team sent back 15 gaps that they had found by hand in one of my epics. I looked at them and every one could be found mechanically. Examples of what it finds now: an export tab that nobody drew, two labels in the design with no data behind them, a "verifying" state that production cannot produce, and a local copy of the epic that was 24 criteria behind the live one.

## Where the AI is

Everywhere, so the interesting part is where it is limited.

![Guardrails](wireframes/03-guardrails.svg)

- **Production code is the source of truth.** For any question on what a product does, the agents must read the production repository and say so when they cannot.
- **Contradictions are kept.** When a new source contradicts a page, both claims stay with their source and date. The first full refresh of the reference zone flagged 12 of them and fixed 38 dead citations.
- **The reviewers do not decide.** They are read-only, they never invent a string, and the skill stops after the report. Applying a decision is a separate request from me.
- **A guard in code for the label problem.** Our ticket tracker creates any label you send, in a shared list of more than 2,000. A written rule was not enough, so the client now refuses the request before it is sent.

## Decisions and tradeoffs

1. **One source at a time.** For my own notes the model ingests one source, tells me what is new and waits. Batch ingest is allowed only for the help centres, which are stable.
2. **Agents read the files at query time.** The product experts read the help centre copy when I ask, so a weekly refresh is enough to keep them current and there is nothing to retrain or re-index.
3. **No automatic fix after a review.** I decided not to build it. A review at planning stage must stay functional, and the first versions told engineers which fields to use, which is not my call.
4. **My voice as a skill, with a lint.** Text that goes out under my name is drafted from a profile built on 1,628 of my own messages (English and French), then checked by a script. In the first blind test I spotted 5 of 6 drafts because they were too tidy. In the second, 2 of 6 passed.
5. **Rules move down a level when they fail.** A rule starts as a sentence in the instructions. If it is missed, it becomes a nudge, then a hard rule in an agent, then code.
