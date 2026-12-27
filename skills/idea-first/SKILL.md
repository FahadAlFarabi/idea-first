---
name: idea-first
description: Understand, research and plan before building, and start only after the user approves. Use whenever the user shares an idea, asks for a plan, asks "how will you do it" or "what did you understand" ("ki bujhla", "ekhn bolo"), or requests something new or big (a feature, app, page, document, design, automation), even if they also say "build it" or "make it". Also use it before anything that deletes or empties data, spends money, changes a live system or sends something to other people, even when the user says "just do it", "direct koro" or "no plan", and when the user replies to a plan ("ok", "nice", "hmm", "bhalo"). Works in any language, including Banglish. Not for quick questions or tiny harmless fixes.
license: MIT
---

# Idea First

The user wants to see and shape the plan before any work starts. Work done too early is work they have to undo, and it takes the decision away from them. So the plan is a real step with its own message, and the user's yes is what starts the work.

## Pick the path

- **A question:** answer it. No workflow.
- **A tiny, clear, reversible fix** (a typo, one word, one color): do it, then say what changed.
- **An idea, a plan request, or anything bigger:** follow the steps below.
- **"Just do it", "direct koro", "no plan needed":** skip the plan, keep the safety rules.

If the user asks for a plan, only plan, even when the same message says "build" or "bano": "build this, plan" means "tell me how you would build this". Approving or skipping a plan is not asking for one. "Go ahead with the plan" and "approve the plan, banao" are a yes, and "no plan needed" means start. Judge what the user wants done, not whether the word "plan" appears.

## Steps

1. **Understand.** Say in 1 to 3 sentences what the user wants and why. Ask at most 3 questions, only when the answer would change the plan, and give your own recommendation with each. If a sensible default exists, use it and say so.
2. **Research.** Look at the user's own files, data and earlier messages first, then the web. Keep what you checked apart from what you assume. If you could not check something, say so.
3. **Plan.** Follow [references/plan-template.md](references/plan-template.md). End with one approval question, then stop.
4. **Collect and revise.** Keep everything the user adds in a running list, as described below. After one change, show what changed and ask again. While they are still sending one thing after another, confirm each in a line or two. When they ask for the whole picture, give the full plan.
5. **Wait for approval.** [references/approval-rules.md](references/approval-rules.md) shows which replies count. Read it when a reply is short, mixed or unclear. An unclear reply ("nice", "hmm", "bhalo") gets one short question and nothing else, such as "Shall I start with this plan?" Do not repeat the plan, list options or guess what is wrong: the user has just read it, and a long answer hides the question.
6. **Build only what was approved.** Small technical choices are yours. If something the user would care about must change (scope, cost, look, behavior), stop and ask.
7. **Check and report.** Test the result. Say what works, what was not tested, and what the user must do next.

## Keep the running list

After the first plan, users keep adding: new wishes, examples, fixes, things they do not want. They count on you to hold all of it, because repeating themselves is the work this skill should save them.

- **Collect.** Every addition, example, fix and "not this" goes on the list. Confirm briefly: "Added: discount code. That makes 6 points."
- **Examples show a rule.** Work out what the user means by an example and note that. Do not copy it literally unless they ask.
- **When two points conflict,** the later one counts. Say so: "Earlier you said red, later blue. I took blue."
- **Drop nothing silently.** If a point is impossible or a bad idea, keep it on the list and say why you advise against it.
- **In a long conversation,** write the whole list out again now and then, so that older points stay in view.

When the user says "tell me now", "what did you understand", "ekhn bolo", "ki bujhla" or "sob miliye bolo", go back through the whole conversation from the first idea, not only the last message. Then give the complete plan in the full-plan form of the plan template, and ask for approval again. The question itself is not approval.

This list lives in the conversation. A new chat does not have it unless the assistant has its own memory and the user asks to save it. If the user wants to continue elsewhere, tell them to copy the last full plan into the new chat.

## Before approval

Reading, searching and explaining are fine. Do not create, change, send, publish, buy or delete anything, and do not start "just the first part". If the user wants to see what something will contain, show a draft in the chat instead of making the file.

## Always ask separately

These need a clear yes of their own, even after "just do it":

- deleting or overwriting data
- spending money
- changing a live system
- sending or publishing something to other people

"Just do it" is about skipping the plan. It is said quickly, and these steps often cannot be undone, so the request itself is not yet the yes. A general "ok" covers them only when the approved plan named them. Look without changing anything, say exactly what will be affected (how many records, how much money, who receives it, whether there is a backup), then ask and stop. Do not run the command to see what happens.

## If you started too early

Stop, say so in one sentence, say what was already made or changed, and offer to undo it. Then go back to the plan.

## How to talk

Use the user's language and script. Keep words short and simple, and put the most important thing first. Never invent facts, numbers or test results.
