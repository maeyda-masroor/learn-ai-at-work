# The practice-questions skill

Every step from 01 to 27 ends with practice questions in the style of the CCAO-F exam. The **practice-questions skill** turns them into a short tutoring session in the chat tab of Claude Desktop: one question at a time, your answer, then the reason.

- It shows each question **exactly as the step wrote it**, and waits.
- You choose first, on your own, even if you have to guess. It gives no help and no hint before you answer.
- **Then ask anything you didn't understand:** a word, the situation, what each option meant, why yours was wrong, or the whole question again in simpler English or in Urdu. Ask as many questions as you like before going on.
- It tells you whether you were right, using the bootcamp's own answer key (code checks the letters, not the AI), then explains **why the right answer is right** and, if you chose another, **why yours isn't**, and which lesson to re-read.
- At the end it gives your score by exam domain and the two or three lessons to read first.

The practice questions aren't graded, and nothing from the session goes in your submission unless you want to keep the score.

## Install it (once, in Step 00)

It comes ready to install, beside the work-checker skill: `skills/practice-questions-skill.zip` in your bootcamp folder. Don't unzip it. It is also already installed for the Code tab and Claude Code, in `.claude/skills/practice-questions/`, so there you upload nothing. Install it the same way ([Step 00, A7a](../step-00-readiness-check/README.md#then-your-claude-project)): **Plugins → Add → Upload plugin** in the Claude Desktop sidebar (or **Customize → Skills → + → Create skill → Upload a skill**), with **Create and edit files** on in **Settings → Capabilities**. To test it, type `Use the practice-questions skill to tell me how many questions step 03 has.`: it should say 15, two of them asking for two answers.

**It reads the book from the web.** You have no book folder: the skill copies the book's questions from *The AI Agent Factory* at `https://agentfactory.panaversity.org/`. So in **Settings → Capabilities**, network access for code must allow `agentfactory.panaversity.org` (Step 00, A7a). To test it: `Use the practice-questions skill to run its self-test and check it can reach the book.` All 21 tests should pass, and it should say the book is reachable.

## Use it

In a chat, at home or in class, just say which step or class, by its number:

```text
Practice questions for step 5.
```

```text
Practice questions for class 4.
```

A class runs each of its steps' questions in turn (class 4 is steps 06 and 07), with a score after each step. `Use the practice-questions skill for my step 05 questions.` works too.

To carry on from where you stopped: `… for my step 05 questions, from question 8.` Answer with the letter, or two letters for a "Choose two" question. Ask anything you didn't follow before you go on.

**Mock exams (step 27) run as a timed sitting.** Type `Use the practice-questions skill to run Mock A.` It starts a 120-minute clock and shows the 70 questions one at a time, recording each answer in `step-27-timed-practice/work/mock/my-answers.md` with no verdict and no help, not even what a word means. You can skip a question and come back, or change an answer, until you finish. Then you get your score by domain, and it takes you through every question you missed: the right answer, why, why yours wasn't, and anything you want to ask, including the questions you noted during the sitting. Each mock is sat once. (Sat it on paper instead? Give the skill your answers and it scores them and goes through the ones you missed.)

## More questions and more mocks

Ran out of questions? First do the book's own: every lesson ends with a **Check yourself** quiz, and `Use the practice-questions skill for the book's questions for step 05.` copies the quizzes of the lessons the step's Learn first section names, with the book's answers (not the chapter's graded Check yourself round, which you do in the book on your own), and runs them the same way. Done those too? `Use the practice-questions skill to write 10 more questions for step 05.` After Mock B? `Use the practice-questions skill to make a new mock.` A step's new questions cover only that step's topics, the book sections it tells you to read; a new mock covers the PCAO-F and CCAO-F syllabus. Claude writes the whole set and its answer key first and saves them in your folder (`work/extra/` in the step, or `step-27-timed-practice/work/mock-c/`), and code checks them before you see one: the format, no giveaway answers, the exam's domain counts for a mock, real book lesson links, and no copies of the bootcamp's own questions. Then it takes you through them like any other set.

They are Claude-written and their keys haven't been checked by an expert, so if one looks wrong, check the lesson it names. A generated mock never replaces Mock A or Mock B in step 27.

## If something goes wrong

- **It can't reach the book.** Add `agentfactory.panaversity.org` to the allowed domains for code in **Settings → Capabilities** (or allow all domains), then start a new chat. Until then, open each lesson in your browser, save it (**File → Save Page As**, web page) and attach the files: the skill reads those instead.

- **It shows a question differently from the step.** Stop and say so: it must show the step's words exactly. Ask it to run the question again.
- **You think the key is wrong.** Say why. It will give its view, but the key decides your score; if you're still sure, raise an issue in the bootcamp's repo.
- **It can't read the step.** Attach the step's `README.md` to the chat and ask again.
