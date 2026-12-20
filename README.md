# AI PM portfolio

Five case studies on products and tools I worked on as a Product Manager at Onclusive. For each one: the problem, my role, what I built, where the AI is and how I measured it.

The code of these projects is private because it runs on company data. Here I show the method and the results. The images are mockups only, drawn in the Onclusive Design System with fictional content. No customer, no price and no colleague is named.

| | Case study | In one line |
|---|---|---|
| 1 | [Product Signal](case-studies/01-product-signal/) | Customer feedback from six sources on 11 products, with an MCP server for the team and a classifier I fixed with evals. |
| 2 | [GEO, AI visibility](case-studies/02-geo-ai-visibility/) | The product that measures how AI assistants talk about a brand, from my prototype to more than 30 of the world's biggest brands within 6 months of launch: specs and mockups, measurement rules, market watch, evals. |
| 3 | [Cockpit](case-studies/03-cockpit/) | My own PM workstation: one queue for Jira, mail and chat, replies drafted in my voice, every send approved by me. |
| 4 | [Second brain and agents](case-studies/04-second-brain-agents/) | A wiki kept by a model, 14 agents, and an epic review that compares the spec with the designs and the production code. |
| 5 | [Concepts and sentiment in one call](case-studies/05-sentiment-benchmark/) | A benchmark on 735 mentions that answered one product question, and the decision that followed. |

## What is in this repository

- `case-studies/`: one folder per case study, with a README and its mockups (SVG).
- `tools/check_clean.py`: a scan that runs before each commit and blocks names, amounts, ticket keys and internal links.
- `tools/preview.py`: a local preview of a README, with no network call.

## How I work

- I write the epic from discovery, the design comes from the epic, and the engineers write their own stories.
- For any question on what a product does, the production code is the source of truth, not the spec.
- A model prepares and reviews. A person approves anything that leaves.
- An eval decides if a change ships, and I say so when the eval itself is the weak part.
