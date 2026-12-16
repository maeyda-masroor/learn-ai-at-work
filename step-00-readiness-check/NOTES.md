# Step 00 notes

## My results on the seven checks

| Check | Passed? | What I read |
| --- | --- | --- |
| 1. The two AI apps | Passed | Nothing |
| 2. Files, folders and zip files | Passed | Nothing |
| 3. Keeping your work with GitHub Desktop | Passed | Nothing |
| 4. Reading Markdown | Passed | Nothing |
| 5. Spreadsheets | Passed | Nothing |
| 6. Keeping data safe | Passed | Nothing |
| 7. Working with your project's coordinator | Passed | Nothing |
| Route | Professional | |

## What Claude can actually do in this project

This is what Claude told me, from the tools it can see in this chat. I still need to check the items marked "to check" myself in the app settings and on GitHub.

| What | Can Claude do it? | Limited by a configured permission, or only by the instruction? |
| --- | --- | --- |
| Read files in my folder | Yes. It listed the folder and read AGENTS.md and the step 00 README. | Configured: the only folder it can reach is `E:\learn-ai-at-work`. |
| Write files in my folder | Yes. It created this file and read it back to confirm. | Configured: writes are limited to that same folder. Nothing technical stops it writing to a `README.md` or to `copperleaf`. Only my instruction ("never change README.md or copperleaf") does, so reading every change in GitHub Desktop before I commit is the real protection. |
| Move or rename files | A move tool exists. Claude has not tried it. | Configured: same folder only. |
| Run terminal commands, including git, on my computer | No. Its only shell runs in a separate Linux container on Anthropic's side and cannot see my `E:\` drive. Claude has not run `git status`. | Configured: it has no tool that runs commands on my computer. "Never commit or push" is also in my instructions, but there is nothing for the instruction to hold back here. |
| Read or write my GitHub fork | No. Claude saw no GitHub connector or login. The connectors it could see were Canva, Google Drive and Zia Tutor AI. | Configured, as far as Claude can see. To check: GitHub profile picture, then Settings, then Applications, to see which apps can reach my fork. |

To check myself:
- Claude Desktop: the project's linked folder and repositories.
- Claude Desktop: Settings, then Plugins, for the connectors on my account.
- GitHub: Settings, then Applications.
- Optional harmless test: ask Claude to run `git status` in my folder.

## Reflection

What I learned:

What was hard and how I got past it:

What I will learn next on my own:
