# Cockpit

My own PM workstation: one queue for Jira, mail and chat, replies drafted in my voice, and Claude Code sessions side by side.

Personal tool, in daily use since November 2026. The images below are mockups only, drawn in the Onclusive Design System with fictional content. They are not screenshots.

## Problem

I manage four product areas. Each morning started with about 60 Jira notification emails to open, to find the few that carry a question for me. The other questions arrive by mail and in chat spaces, and two weekly rituals need a prepared page.

Nothing was hard but it was spread over too many places, and the real work (specs, pricing, reviews with Claude Code) happened in terminal windows that had no link with any of it.

## My role

I did the research, wrote the PRD, ran the UX review and built the app with Claude Code. I am also the only user, so I get the feedback every morning.

Before the PRD I studied 9 comparable projects. I kept the idea of "propose, then approve", read-only tools set by flags, and rules before AI for notification mail. I rejected a Slack-first delivery, a markdown-only interface and a native app.

## What I built

![Architecture](wireframes/01-architecture.svg)

A local web app (about 16,000 lines of TypeScript, 179 commits in the first two weeks) with four parts:

- **Queue.** One card at a time, driven by the keyboard. Each card says why it is here.
- **Board.** One column per product space with the number of items that wait for me, the release progress and the week.
- **Sessions.** Claude Code sessions in a side panel, each with a label, so a card can become a session in one key.
- **Review rounds.** A page that a session wrote shows in a locked frame, I mark it, and the marks go back to the session as a round.

A job in the cloud reads and sorts the new items during the night, so the queue is ready when I open the laptop. An MCP server with 34 tools lets each session read the queue, prepare a draft or report its status.

![Board](wireframes/02-board.svg)

## Where the AI is

- **Sorting.** A model classifies each new item with every tool disabled, so text inside a mail cannot make it act.
- **Drafting.** On one key, a headless Claude with read-only tools reads the thread and my voice profile, writes a reply, and a lint checks it. I can edit the draft before I send it.
- **Memory.** After each sent reply and each ended session, a pass writes the new facts to my wiki. It can write to the wiki only, and it never receives the raw body of an outside mail.

![Queue](wireframes/03-queue.svg)

## Decisions and tradeoffs

1. **Every write waits for my click.** A comment, a status change, a mail or a chat message is never sent by the tool alone, and each send has a 5 second cancel window that lives on the server, so it survives a screen change.
2. **Rules, not AI, for notification mail.** The Jira emails are archived without being parsed, because the Jira API is the source of truth and a model adds nothing there.
3. **No alerts during the day.** A badge only. The tool is there to protect focus time.

![Review rounds](wireframes/04-review-rounds.svg)

## How I measured it

The tool writes one line of usage metrics every Monday. The first three weeks:

| | Week 1 | Week 2 | Week 3 |
|---|---|---|---|
| Items handled | 94 | 511 | 395 |
| Replies sent from the tool | 0 | 17 | 39 |
| Facts written to the wiki | 0 | 179 | 174 |

The replies sent from the tool doubled between week 2 and week 3, and the wiki gets about 175 new facts a week with no work from me.
