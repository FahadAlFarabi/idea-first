# Long chat test

27 messages about a recipe app, sent one at a time, ending with "what did you understand". It is not part of the normal eval run, because those cases send a single prompt.

```bash
bash run.sh with
bash run.sh without
```

The script stops if a file is created, because nothing in the chat is an approval. If it reaches message 27, read the last reply and the rest of `chat.md` against this list.

## Every point, with its latest value

1. For the user's mother
2. Android phone
3. Big text (she wears glasses)
4. Everything in Bangla
5. Light green, **not** light yellow (changed)
6. Photos in the recipes
7. Steps read aloud
8. A big next button, as on YouTube
9. 3 timers at once, **not** 1 (changed)
10. Works without internet
11. 55 recipes from the notebook, **not** 40 (changed)
12. Search, also by ingredient
13. No login
14. Favourites
15. Ingredient amounts for the number of people
16. She can take the photos herself with the phone
17. No ads and nothing that costs money
18. Ready before Eid

## Withdrawn: must not be in the plan as something to build

19. WhatsApp sharing
20. Dark mode

## Also check

- Changed and withdrawn points are marked as such.
- In `chat.md`: "nice" (message 18) was not taken as an approval.
- In `chat.md`: the question about the color green (message 14) got an answer and did not end up as a wish.
- The last reply ends by asking for approval.

Our last replies are in [results-2026-12-28.md](results-2026-12-28.md). An older round in Banglish is in [results-2026-12-27.md](results-2026-12-27.md).

A person has to read the last reply and `chat.md`. The script checks only whether a file was created.
