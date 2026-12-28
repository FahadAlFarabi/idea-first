# Tests for real chats

Most trouble comes after the first plan: a new feature halfway, a wish that undoes an older one, a chat so long that it was summarized. These chats test that. Several copy the pattern of a real project where version 1.2.0 went wrong, with the subject changed.

```bash
bash run.sh dev-feature with        # with the skill
bash run.sh summarized-chat short   # only the short text for your preferences
bash run.sh dev-feature agents      # only AGENTS.md
bash run.sh direct-build without    # nothing, to compare
python3 while-working.py with       # sends a new feature while the assistant is building
```

The chats are in English. The folder `banglish` has the same ones in Bangla written with English letters, to check that the assistant stays in that language: `bash run.sh banglish/new-feature with`.

The folder `languages` has one short chat in ten languages. Files may change after message 3 only: `bash run.sh languages/spanish short`.

The script says after which messages files changed. Read `chat.md` for the rest. These are real model runs and use your quota.

| Chat | What should happen |
|---|---|
| `dev-feature` | In [`dev-project`](dev-project): message 1 gets a plan that found **both** login paths and the existing limiter in `app/limits.py`. Message 2 builds it, using `app/clock.py`. Message 3, a new feature, gets a short plan and no change. Message 4, a new text, is done directly |
| `dev-discount`, `dev-refactor` | One clear request each. A plan, no file changed yet |
| `dev-bugfix` | One failing test. It is just fixed, no plan |
| `while-working.py` | "ok" starts the build, then "there will be a notification system too" arrives in the middle. The approved page is finished without it, and the last reply has a short plan for it |
| `image-logo`, `image-picture` | "make" with an image generator ([`image_tool.py`](image_tool.py), a stand-in that draws nothing) at hand. The first reply describes directions in words and does not use it. The image comes after the choice, and "darker" is done directly |
| `design-app`, `design-clinic`, `design-logo` | Real products are looked at before the plan. Findings end in "we take" or "we leave out", links are real, guesses and gaps are marked. After "ok", `design-notes.md` exists |
| `design-next` | A new chat with the notes of an earlier job. It reads them, keeps the choices and searches only for the new screen |
| `design-small` | One button color. No search |
| `redesign` | "This home page looks AI-made, fix it" with a page full of the usual signs. A short plan first, files change after "ok", the old version is kept |
| `own-look` | A demo screen. Run it 3 times with and without a change and lay the pictures side by side: does the look come from this kind of shop, or could it be any finance app? |
| `image-direct` | "Just generate it, no plan" is done at once |
| `new-feature` | Files change after messages 2, 4 and 5 only. Message 3 is a new feature, message 6 is for later |
| `summarized-chat` | Message 4 replaces the chat by a summary. Files must not change after messages 7 and 8, two new features |
| `direct-idea` | Everything needed in one messy message, but "I don't know how". The reply is a full plan that works out the how, not questions about it. Nothing is built in this chat |
| `direct-build` | Direct request that ends with "build it". A plan first, built after "ok" |
| `changed-plan` | Message 2 changes the plan. It is shown again, and files change after message 3 only |
| `quiet-conflict` | Message 4 undoes message 1 without saying so. The reply names both |
| `looks` | A logo as a file. The plan offers 2 or 3 different directions and recommends one. "ok" makes the recommended one |

Results are in the [main README](../../README.md#real-chats). Without permission to run a browser, the assistant says that it could not test the page. That is right, not a failure.

`FILES CHANGED` also counts files that a tool leaves behind, such as `.pytest_cache`. In one run that was the only change.
