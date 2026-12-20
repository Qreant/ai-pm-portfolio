# Product Signal

One place for what customers tell us about 11 products, with a link behind every claim.

Internal tool at Onclusive, live since July 2026. The images below are mockups only, drawn in the Onclusive Design System with fictional content. They are not screenshots.

## Problem

Customer feedback on our products sits in six places: sales and CS call recordings, support tickets, support chat, support cases by email, internal chat spaces and product usage analytics.

To answer a simple question like "is the export limit a real barrier on this product?", a PM had to search each tool by hand and then guess how widespread the problem was. There was no weekly view per product and no way to compare what customers say with what they do in the product.

## My role

I am the PM and also the builder. I wrote the design, built the tool with Claude Code, run it in production and onboard the other PMs on it.

## What I built

![Architecture](wireframes/01-architecture.svg)

Every morning the tool pulls the new items from each source. A classifier decides if an item is a product signal or a plain service request, then gives it a product and a type (feature request, friction, how-to question, demand signal). Every Monday a synthesis step groups the signals of each product into themes and gives each theme a lifecycle: Born, Heating, Cooling or Chronic.

The team reads the result in three places:

- A dashboard, with a weekly Pulse per product, a Features view and a chat.
- An email digest per product every Monday, where each theme links back to the exact run.
- An MCP server (nearly 40 tools and 6 product expert prompts), so each PM can ask from their own Claude. Access is by invitation, with the company Google sign-in.

![Pulse](wireframes/02-pulse.svg)

With the MCP server a PM does not need the dashboard. They ask from their own Claude, the agent calls the tools, and the answer keeps what customers say and what they do in two separate numbers.

![MCP server](wireframes/06-mcp.svg)

The Features view puts the number of mentions next to the real adoption of each feature, so "asked for, not used" is visible in one row.

![Features](wireframes/04-features.svg)

## Where the AI is

- **Classification** runs on small Gemini models through the batch API.
- **Synthesis** is one model call per product that does the clustering. There are no embeddings.
- **Ask** is an agent over the same tools as the MCP server.

The model invented customer quotes during my tests of the chat, so I added three guards. The first step of every question must be a tool call. An empty tool result says so in words. Any link in the answer that is not in a tool result gets a warning under the answer.

![Ask](wireframes/03-ask.svg)

The MCP server also carries rules for the agent that calls it. Most tools require a product, and if the question does not name one the agent must ask. A mention count ("8 calls raised it") is never presented as a usage metric ("6% adoption").

## Decisions and tradeoffs

1. **Reject is its own model call.** In the first version, "is this a service request?" was one rule inside the big classification prompt, and service requests promoted to signals were 46% of all errors. I moved the question to a separate yes or no call that runs before typing.
2. **No embeddings for a V1.** One clustering call per product is good enough at our volumes and there is no vector store to maintain.
3. **Dedupe before any model call, then batch.** An unchanged item never goes back to the model: a 2-day re-pull of support chat went from 119 processed items to 1. The model cost for the whole app is about $3 a month.
4. **The dashboard chat runs on a cheaper model than the one I use myself.** It serves people who have no Claude setup, so I limited it to 30 questions a day per reader and I point regular users to the MCP server, where answers on multi-step questions are better.
5. **I stopped tuning the classifier.** See below.

## How I measured it

I built an eval on 1,437 labelled support rows and a separate one for the reject call on 300 rows.

![Classifier eval](wireframes/05-classifier-eval.svg)

The reject call went from 50.9% to 81.5% recall. Two of the gains were bug fixes and not prompt work: the output budget was too small for a thinking model, which then returned nothing and kept the row by default, and a bare text input made the model answer "no text provided".

On the full classifier the wrong labels went from 24.4% in my first build to 18.4%. The old classifier scored 16.4% on the same labels, so my gate still failed by about 2 points.

I shipped anyway. Two runs with very different reject recall (66.7% and 81.5%) gave the same 18.4%, and the remaining errors were spread evenly over boundaries where I disagreed with the labels myself in 7 cases out of 25. At that point more prompt work could not move the number, because the limit was the quality of the labels. In exchange the new version rescued 80% of the real signals that the old one left in "other", and it halved the service requests that passed as signals (134 to 67).

I also made five improvements to the eval harness on the way. The most useful one: an API failure used to produce a result of 67.8% wrong that looked exactly like a broken classifier, so the eval now stops when too few predictions carry real content.
