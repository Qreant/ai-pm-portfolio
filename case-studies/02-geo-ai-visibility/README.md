# GEO, AI visibility

How do ChatGPT, Gemini and the other AI assistants talk about a brand, compared with its competitors? I am the PM of the product that measures it at Onclusive.

The images below are mockups only, drawn in the Onclusive Design System with fictional content. They are not screenshots of the product. Vendors, brands and prices are left out on purpose.

## Problem

People now ask an AI assistant where they used to search. A communication team has no view of what the assistant answers about their brand, which competitors it names first and which sources it reads. The product has to turn free text answers, different on every engine and every day, into numbers a client can follow over time.

For a PM the hard part is that nothing is stable: the engines change, the answers have no fixed structure, and ten competitors ship something every week.

## My role

I own the product decisions: what we measure and how, the setup flow, the screens, the epics. The engineering team builds the production app. Around it I built my own tools with Claude Code, to decide with evidence and not with opinions.

## Result

GEO started with my own prototype. We took it to market in 4 months, and within 6 months of launch more than 30 of the world's biggest brands had bought it.

![Overview](wireframes/01-overview.svg)

## What I built

**1. A prototype.** A personal app that asks the same questions to several AI engines in parallel and merges the results. It let me test the idea and the prompts before any production work.

**2. Specs and mockups.** The setup flow as a wizard in 4 steps (brand and country, categories, prompts, review), the dashboard and the display of natural answers, each with a clickable mockup before the epic.

![Wizard](wireframes/02-wizard.svg)

![Dashboard](wireframes/03-dashboard.svg)

**3. Measurement rules.** When we moved to natural answers (the text a real user sees, not a JSON we ask for), every metric had to be defined again. I collected 678 answers through 5 capture routes, labelled 313 of them by hand and wrote a register of about 30 decisions, each with its options and its evidence.

**4. A market watch.** One fixed list of 55 capabilities, one research agent per vendor, two verification passes, and a matrix of 10 vendors plus us. A weekly job checks 48 pages: it fetches and compares them with no model, and a model reads only what changed.

![Capability matrix](wireframes/04-capability-matrix.svg)

**5. An MCP server over the reports (alpha).** 17 tools and 3 prompts, to ask questions on a report in plain language. It is an alpha that we use internally, it is not available to clients yet.

## Where the AI is

In the product, several engines are queried and a model parses each answer: is the brand named, in which position, with which tone, from which sources.

In my own tools, agents do the reading that I cannot do at this volume (vendor documentation, changelogs, hundreds of answer pages), always against a fixed list of questions or a rubric, and with a second pass that verifies the first.

## How I measured it

![Eval layers](wireframes/05-eval-layers.svg)

The MCP server has three eval layers and all three pass: 672 deterministic checks, a protocol test, and an agent eval with a model as judge (50 visible questions, 18 held out, 9 added after fixes).

The result I keep from it is another one. Over 51 review loops I made about 80 corrections, and only 6 of them had shown as an eval failure. In one case two reference answers contained the error themselves, so the questions passed because of it. A green eval proves the common paths, the reviews with unusual inputs find the rest.

I also ran a stress test of the product before a release: 40 brands on staging, 975 answer pages read blind by agents against a rubric, and 5 bugs filed for the team.
