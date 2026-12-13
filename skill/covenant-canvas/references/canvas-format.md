# The canvas file

One plain-text file named `<service>.canvas.md`. You write it; the founder can read and edit it. `scripts/build_canvas.py` turns it into the page. Leave a field out, or leave it empty, until there is something to put in it.

## Template

```markdown
# Name of the service
team: who is answering
date: 14 Dec 2026
round: 1

## Where we start
what: What we do, and for whom.
pays: Who pays us.
steers: The number that steers us today.
goal: Our one real-world goal.

## People and agents
agents: What AI agents do here, whose they are, who answers for them.
remove: Frustrating friction to remove.
keep: Fruitful friction to keep.

## Promise 1
words: The promise in their own words.
score: 1 | what shows it
aim: 2
- business | a change in the business model, pricing, policy or incentives
- algorithms | a change in feeds, ranking, recommendations, automation
- agents | a change in what AI agents may do, or how they are labelled and owned
measure: the number they would publish | the target | publish
pays: Who trusts us more, what cost falls.

## Promise 2
...

## Moves
- 30 | what we will do | owner | how we will know
- 60 | ... | ... | ...
- 90 | ... | ... | ...

## Open questions
- a question nobody could answer today | who will find out

## Session log
- 14 Dec 2026: what surprised them, in their words.

## Next session
- things to ask the team or members
```

## Rules

- One line per field. A second line with the same key is joined to the first (except `score:` and `aim:`, where the last one wins).
- A measure with no target: `measure: what | | track`.
- A mark at the end of a move line applies to its last cell; put the mark inside the cell it belongs to.
- Keep `team:` under about 30 characters; marks do not work on it.
- `score:` and `aim:` take 0, 1, 2 or 3. The text after `|` on the score line is what shows it.
- `measure:` is `what | target | publish` or `what | target | track`. Publish means they would show the number to members; track means they would only watch it internally for now. Target and mode are optional.
- Changes under a promise are list lines starting with a layer: `business`, `algorithms` or `agents`.
- Moves start with the day (30, 60, 90).
- Sections the page does not show (`## Session log`, `## Next session`, any other heading) stay in the file untouched.

## From the paper canvas

| On the printed sheet | In the file |
|---|---|
| Our service, Team, Date, Round | the `#` title, `team:`, `date:`, `round:` |
| Where we start: what we do | `what:` |
| Who pays us, and which number steers us today | `pays:` and `steers:` (two lines, printed in one field) |
| Our one real-world goal | `goal:` |
| Role of agents: AI agents | `agents:` |
| Frustrating friction to remove, fruitful friction to keep | `remove:`, `keep:` |
| In our words | `words:` |
| The business, The algorithms, AI agents | `- business \| ...`, `- algorithms \| ...`, `- agents \| ...` |
| One measure, publish or track | `measure: what \| target \| publish` |
| Score | `score:` (the paper has no 90-day aim; add `aim:` only if they give one) |
| How it pays, rows 1 to 5 | `pays:` under each promise |
| Move 1, 2, 3 | `- 30 \| ...`, `- 60 \| ...`, `- 90 \| ...` in that order |
| Parking lot | `## Open questions` |

"??" on paper is an open question. "-" or an empty cell stays empty. Write the paper scores into the session log before changing any.

## Marks

Put a mark at the end of a line's text:

- `(model)`: you proposed it and they have not confirmed it. Remove the mark once they say yes, or reword it in their words.
- `(check)`: one person's answer on something the team should confirm.
- `(guess)`: they said it but are unsure.
- `(aim)`: words for a promise that say what they want to be true, not what is true today. Shown as "not yet true".

The page shows these as small tags, and the builder counts them. A canvas with many `(model)` lines is a draft of yours, not their covenant. Say so if it happens.

## Wording

- Their words, tidied: shorter, grammatical, no filler. Never stronger than what they said.
- Specific over general. "No sponsored placement in the concert ranking" beats "transparent algorithms".
- A measure is something that can be counted, with a unit or a share, and a target if they have one.
- Keep fields short enough to print: one or two sentences. Longer thinking belongs in the conversation or under a heading of its own in the file.
