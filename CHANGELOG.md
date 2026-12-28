# Changelog

## 1.4.0 (2026-12-28)

- New `design-research.md`. Before planning an app, website, logo or other design, the assistant looks at real products for the same job: why they are made that way, what users praise, where they get stuck, and how they work on phone, tablet and PC. The plan shows what it takes and what it does differently.
- Reasons are marked as "they say", "users say" or "my guess". Pages that would not open, and things it could not find, are named. It learns how something works and copies no look.
- After your yes it saves the lessons and your taste in `design-notes.md`. The next design job reads that first and searches only for what is missing. Where an assistant cannot keep files, it gives you the notes to keep.
- Small changes need no research.
- Opens its guide files only when a job needs them, all at once. A code plan reads 15 to 26% less.
- Tested in 10 languages. In the short and full text and in `AGENTS.md`, praise such as "nice" is no longer read as a yes in other languages, and "build it" gets the plan first.
- All tests are in English now. The Banglish chats stay as a language check.

## 1.3.0 (2026-12-28)

From reading a long real project where 1.2.0 was used:

- A new feature after building has started gets a short plan and waits for a yes, also in a demo. Bugs and small changes are done directly.
- That also holds for a feature sent while the assistant is still working: it finishes the approved part and asks at the end.
- Works after a long chat was summarized. The short text for your preferences now carries this rule, because the summary often keeps nothing else.
- Say what you need and what it does, and the plan comes straight away. Working out the how is the assistant's part.
- Stays in the language you chat in, also after you paste English text. The short text switched to English 6 of 6 times before, now 0 of 6. Banglish is no longer open to being read as Hindi.
- The first reply no longer hints at a list of things to answer.
- Names a wish that quietly undoes an earlier one.
- With an image, video or sound generator at hand, the first reply never uses it. It describes 2 or 3 directions in words, recommends one and waits, also for "make a logo". Found in a real chat in another assistant, where the picture came before any question.
- New `avoid-ai-look.md`: ideas come from what the thing really does, the usual signs of generated work are left out unless you ask for them, and the result is checked before you see it. For logos, pictures, screens and text.
- New description, so that the skill also loads for a clear coding request such as "add rate limiting to login". With the old one it stayed off in 4 of 8 tries.
- "Fix the look" counts as a redesign: a short plan first, and the old version is kept. Before, the whole page was replaced without a question in 4 of 4 tries.
- For an animation or the look of a whole app: 2 or 3 small samples first. For a logo, 2 or 3 directions to choose from. Not for a quick demo or a simple page.
- Tests with your own files, where you will use the result, and says where it did not.
- "Remember this for later" is noted, not built.
- New tests in `tests/after-approval`, two of them for developers with a small project.
- One-command install and a picture in the README.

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
