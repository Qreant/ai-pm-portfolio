# Concepts and sentiment in one call

A benchmark to answer one product question: can the same model call give the key concepts of a mention and its sentiment, without a loss on sentiment?

Done at Onclusive in October 2026. The charts below show the real results, drawn in the Onclusive Design System. The models are anonymous and the sample is not published.

## Problem

We process a very large volume of mentions (news, social, reviews) and each one gets a sentiment. The idea on the table was to also extract a few key concepts per mention, the 3 to 5 words that explain it, and to do it in the same call to keep the cost flat.

Two things were not known: the quality we could expect on concepts, and the price we would pay on sentiment, which customers already use every day.

## My role

I designed the benchmark, built the sample and the scoring scripts with Claude Code, ran it and made the recommendation. I started with the research, because the brief quoted "studies where 5 words explain a text". I did not find such a study. The closest work is on key phrases, about 5 per document, and I took the scoring method from there.

## What I built

![Method](wireframes/01-method.svg)

- **A balanced sample** of 735 real mentions over one year, 6 languages by 8 source types, with the same target per cell so that English news does not decide the result.
- **Gold labels** from the best model I had, run as 8 parallel agents on the same prompt and schema as the candidates.
- **A ceiling.** A second, independent pass of the same model on 49 mentions. It agrees with itself at 91.8% on sentiment and at about 73 F1 on concepts.
- **Three candidates:** a large fast model, a small fast model from the same family (with two field orders), and a small classifier model that cannot generate text, so I gave it 30 yes or no tags built from the first half of the gold concepts and tested it on the second half.

## Where the AI is

In the thing being tested, and in the test itself. The gold labels come from a model and not from people, which is why the ceiling matters: choosing concepts is subjective, and every score has to be read against 73 and not against 100.

## How I measured it

![Sentiment](wireframes/02-sentiment.svg)

On the small fast model, the second task cost 4.3 points of sentiment (82.7% to 78.4%). On the large one there was no loss, but it costs about 3.9 times more for the same volume. The classifier lost almost nothing (86.4% to 86.1%).

![Concepts and cost](wireframes/03-concepts-cost.svg)

On concepts the two fast models land at 55 to 57 F1 for a ceiling of 74. The classifier does better on its tags (63.5) and is much faster, but a fixed list of 30 tags can express only 81.8% of the gold concepts, and the tag questions cost about 6 times its sentiment-only call.
