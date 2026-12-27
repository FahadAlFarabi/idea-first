# Changelog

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
