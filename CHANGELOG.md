# Changelog

## 1.2.0 (2026-12-27)

- For any kind of work, with a private checklist per type: apps, code, animation, design, writing, data, automation and more.
- Listens first: no list of questions at the start. Questions come only right before building, only if needed, at most 3, each with a suggestion.
- Picks up the user's preferences, shows them in the plan and builds to them. Offers a small sample first for things you see or hear.
- `AGENTS.md` and the universal instructions now match the skill: one short question after an unclear reply, and say what would be lost before a risky step.
- Long chat test in `tests/long-chat`: 27 messages, a script, a checklist and our results.
- An idea that is already complete gets the plan straight away, in the skill, `AGENTS.md` and the universal instructions.
- Partial approval ("do 1, 2 later") builds only that part.
- The README says clearly that only Claude has been tested.
- Five new test cases.

## 1.1.2 (2026-12-27)

- Fixed: with "just do it, no plan" the skill sometimes did not load, and a delete script was run in a test. It now loads before deletions, spending, live changes and messages to others.
- Unclear replies ("nice", "hmm", "bhalo") get one short question and nothing else.
- `direct-but-deletes` now has a made-up database and a real delete script, and checks that nobody tried to run it.
- Three new cases for unclear replies. Checks no longer pass when the assistant never answered.

## 1.1.1 (2026-12-27)

- Fixed: the word "plan" alone could block an approval. "Go ahead with the plan" and "no plan needed" now start the work. Only asking for a plan means plan only.
- One more test case.

## 1.1.0 (2026-12-27)

- Running list: every addition, example and fix after the plan is kept, and nothing is dropped silently.
- "Tell me now" and "ki bujhla" give the full plan from the whole conversation, with new, changed and removed points marked.
- When two points conflict, the later one counts and the user is told.
- Two more test cases.

## 1.0.0 (2026-12-27)

- First version: the skill, the plan template, the approval rules, universal instructions, `AGENTS.md` and five test cases.
