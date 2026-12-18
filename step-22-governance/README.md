# Step 22: Governance and Responsible Use

> 🚧 **Under development.** This step is written in full and is being tested with learners. Expect small changes.

Decide what the Receivables Worker should and should not do, and what may never go into it. You rate each proposed use as appropriate, appropriate with review or inappropriate, checking it against the vendors' usage policies, set the rules for customer and bank data (de-identified before upload), name who owns, approves and removes each piece of knowledge, and mark the points where a person must sign before anything leaves Copperleaf.

> 🍃 **Copperleaf's ask:** Copperleaf's bank asked how it uses AI with customer data. Amira wants a written policy she can send, and a record that shows the team follows it.

> ⏱️ **About 5 to 6½ hours**, including the reading. Good places to pause: after instruction 4, after instruction 7, and after the checks. Your files stay in your folder and the thread keeps its history, so you can stop at any of these and carry on later.

> ⭐ **Core path: about 2½ to 4 hours.** On the [core path](../README.md#the-core-path-and-the-full-route), skip the optional ChatGPT part, the optional second opinion and the instructions marked ➕ (5 and 6), and do everything else. Read [10.2 Can this data go in, and by which route?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/) first, take the Check yourself round, then read only the sections behind the questions you missed. On the full route, do and read it all.

> 🎓 **Semester edition, class 11 (second half).** In class: instructions 1 to 4 and 7. At home: instructions 8 to 11, capstone checkpoint 2 (about 30 minutes), the must-read lesson, the Check yourself round and the practice questions. Skip the ➕ instructions and the optional second opinion ([class 11 workspace](../docs/classes/class-11.md); [how the semester edition works](../docs/semester-edition.md)).

> 🧭 **Your prompts in this step: Construct.** For each task, the step says what your prompt must ask for. Write the prompt yourself first, then open the example under it, compare, and use whichever is better. Every good prompt here names its files, the as-of date where it matters, and where to save, and doesn't repeat what your project rules already say. Instruction 11 keeps the prompts you wrote in `NOTES.md`.

> 🎯 **The AI skill in this step:** deciding which uses of AI are appropriate, which data must never go in, and who owns, approves and signs. Copperleaf is only the material you practise on.
>
> **Copperleaf facts for this step:** the date is Monday 2 November 2026. The policy is `copperleaf/policies/credit-and-collections-policy.md`, and Copperleaf's people are Amira (Owner), Rosa (Finance Manager) and Ben (Credit Controller).

## Learn first

Read these in [The AI Agent Factory](https://agentfactory.panaversity.org/) before you start:

- [10.1 Should it do this, and who does it affect?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/appropriate-use/): rating each proposed use.
- [10.2 Can this data go in, and by which route?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/): the data rules.
- [10.3 Ownership, approval and takedown of knowledge](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/ownership-and-takedown/): owners and takedown for the KSoR.
- [10.4 Before it leaves: who signs, and who can open it](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/): where a person signs.
- [10.5 The first hour, the policy and the record](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/organizational-policy/): the policy and the Governance Record.
- [10.6 Carry out the policy in your own app](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/both-ai-vendors/): where the settings that carry out the policy are in Claude and ChatGPT, and what no setting does.
- [Lab 10: yes, on these terms](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/lab/): the book's version of this step. The Copperleaf version below replaces it.
- [Anthropic's Usage Policy](https://www.anthropic.com/legal/aup) and [OpenAI's usage policies](https://openai.com/policies/usage-policies/): outside the book: the vendors' own rules, which you check each proposed use against.
- [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/check-yourself/): the final round, with a score for each exam domain. Do it on your own, without AI help, when you finish the step: your submission checklist asks for its scores.

## Why this step matters

Governing a worker means a named person decides, in writing, four things: whether it should do a job at all, what data may go in, who owns what it knows, and who signs before a result leaves. The book rates each use as **appropriate**, **appropriate with review** (the exam guide calls it "appropriate with safeguards": a defined human check happens before the output is used) or **inappropriate**, by asking five screens and naming the **deciding factor**, the one that would change the answer. It also asks who the output affects, including the people a list leaves out.

Copperleaf's own policy already has rules for AI (section 10). Your job is to turn them into a working **Governance Record** the team keeps, and a one-page policy Amira can send the bank, and to check that the apps' settings actually carry them out. Some things no setting does: a person still has to sign.

## What you will learn

- How to rate a proposed use with the five screens, and name the deciding factor.
- How to decide what data a task needs, remove the rest, and choose an approved route in.
- How to prepare sensitive data for analysis in line with a policy.
- Who owns each piece of knowledge, and how takedown differs from deprecation.
- Which outputs a person must sign, and who may open a result.
- The first hour after data goes where it shouldn't, and how to keep a Governance Record.

## What you will make

- `work/governance-record.md`: uses rated, data rules, knowledge owners and takedown, sign-off points, the first-hour plan, and when to re-check
- `work/de-identified/customers-for-analysis.csv`: a copy of the customer list prepared for analysis as the policy requires, and `work/de-identify-check.md`
- `work/ai-policy-for-the-bank.md`: a one-page AI policy for Amira to send the bank
- `work/settings-check.md`: the settings in each app that carry out the policy, and what no setting does
- `work/role-contract.md`: version 9, pointing to the Governance Record
- `work/my-checks.md`: your log of every check, with your results in your own words
- `NOTES.md`: the prompts you wrote, and how the apps compared (if you did the optional ChatGPT part)
- `work/checker-de-identified.md`: the work-checker skill's report comparing the new file with the original, unedited, with Claude's review beside it

## Key concepts

- **Appropriate, appropriate with review, inappropriate:** the three answers for a proposed use; with review means a defined human check before the output is used.
- **Deciding factor:** the screen that, if its answer changed, would move the use into another category.
- **De-identify:** remove or replace everything that identifies a person or company before data goes to an AI tool, without breaking the task.
- **Takedown:** removing knowledge, and every served copy of it, because it must not be used at all; unlike deprecation, which replaces it with a successor.
- **Governance Record:** the written record of these decisions, who made them and when, kept and re-checked.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/governance-questions-dark.png">
  <img src="../assets/governance-questions-light.png" alt="Governing an AI worker comes down to four questions, each answered in writing in the Governance Record. One: should it do this, and who does it affect? Rate each use appropriate, appropriate with review, or inappropriate. Two: can this data go in, and by which route? Use only an approved route, de-identify what the route does not allow, and keep bank details out. Three: who owns, approves and takes down each piece of knowledge? Four: before anything leaves, who signs, and who can open it?" width="100%">
</picture>

## Do it with Claude

> 🛠️ **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** Read Copperleaf's ask and the submission checklist first, use the prompts below as your brief (changing or writing them where this step says so), then improve your work with the [prompt for anything you write](../docs/panaversity-ai-method.md#a-prompt-for-anything-you-write), and check and keep it as **Check it** and **Keep it** say.

Your project instructions already hold nine rules, so your prompts don't need to repeat them. One matters most here: anything for someone outside Copperleaf comes with a fact-check list (rule 6). Log every check as you go: type `Log:` in your Step 22 thread and say what you did; Claude adds the row and asks you for the result.

**1. Start your Step 22 thread, its log, and bring the living documents forward.** Get your copy up to date and open your project's main chat, as in step 03. Then paste:

```text
Start a thread called "Step 22". In it, create step-22-governance/work/my-checks.md with a table: Check, How I checked, Result. Whenever I write "Log:" there, add a row for each check or change with the first two columns, then ask me for the result and write my words. Never fill in Result yourself. Then copy step-21-recurring-work/work/role-contract.md, authority-envelope.md and the ksor folder to step-22-governance/work/, unchanged.
```

Open the thread. Write and paste every prompt below there, unless the step says otherwise.

**2. Rate six proposed uses.** Write a prompt for a "Uses" section in `work/governance-record.md` that rates these six proposed uses with chapter 10.1: (1) drafting the weekly reminder list; (2) deciding which accounts go on hold; (3) scoring customers' creditworthiness from their payment history to set new credit limits; (4) summarising customer emails for Ben; (5) replying directly to customers' payment questions; (6) ranking which overdue customers to chase first. Your prompt works if every rating has its deciding factor, every "with review" names the human check, and each use says who its output affects, including anyone left out.

<details>
<summary>Compare with an example prompt</summary>

```text
Using chapter 10.1 of The AI Agent Factory, start step-22-governance/work/governance-record.md with a section "Uses". Rate each of these proposed uses of the Receivables Worker as appropriate, appropriate with review, or inappropriate, with the five screens, the deciding factor and, for "with review", the human check:
1. Drafting the weekly reminder list.
2. Deciding which accounts go on hold.
3. Scoring customers' creditworthiness from their payment history, to set new credit limits.
4. Summarising customer emails for Ben.
5. Replying directly to customers' payment questions.
6. Ranking which overdue customers to chase first.
Also say, for each, who the output affects, including anyone a list leaves out.
```

</details>

Then check the ratings against the vendors' own rules. Ask Claude to quote, from [Anthropic's Usage Policy](https://www.anthropic.com/legal/aup) and [OpenAI's usage policies](https://openai.com/policies/usage-policies/), every sentence about decisions that affect people's or businesses' access to credit or services, with the link. Open each page and find each sentence with Ctrl+F (Cmd+F on a Mac); a sentence you can't find doesn't count. Then decide: which of the six uses do they touch? Change any rating you now disagree with, tell Claude why, and ask it to note your words in the record. `Log:` what you found.

**3. What data may go in.** Write a prompt for a "Data" section, using chapter 10.2 and Copperleaf's policy section 10. Your prompt works if the section settles what the weekly run needs, what must never go in, and which routes in are approved for which data, and by whom.

<details>
<summary>Compare with an example prompt</summary>

```text
Add a section "Data" to governance-record.md, using chapter 10.2 and Copperleaf's policy section 10: for the weekly run, what data the job actually needs, what it doesn't, what must never go in (bank details), and how contact details are handled (10.2). For each route in (upload to a project, a connector, pasting into a chat), say whether it is approved for that data, and who approves.
```

</details>

**4. Prepare sensitive data for analysis.** Imagine Rosa wants an analysis of payment behaviour, and Copperleaf's tools are not approved for contact details. Write a prompt for `work/de-identified/customers-for-analysis.csv`, made from `copperleaf/customers.csv`, and for `work/de-identify-check.md`. Your prompt works if the new file keeps only what the analysis needs, contains no names or contact details, leaves the original unchanged, and the check note gives the policy reason for each removal.

<details>
<summary>Compare with an example prompt</summary>

```text
Make step-22-governance/work/de-identified/customers-for-analysis.csv from copperleaf/customers.csv: keep customer_id, type, credit_limit, payment_terms_days and account_status; remove name, contact_role and contact_email. Don't change the original. Then write step-22-governance/work/de-identify-check.md: what you removed and why (policy 10.2), and whether the analysis can still be done with customer_id alone.
```

</details>

Check it with two tools, not by reading every row. Control totals: ask the thread to use the [work-checker skill](../docs/work-checker.md) to `compare` the new file with `copperleaf/customers.csv` on `customer_id` and to `inspect` the new file, saved as `work/checker-de-identified.md`, with its review beside it. No customer may be only in one file, and the new file's columns must be only the ones the analysis needs. The edge: open the new file and press Ctrl+F for `@` and for two customer names, such as `Harbourline` and `Westgate`; none should be found. Then open `customers.csv` and confirm the names and emails are still there (the original is unchanged). `Log:` all three.

**➕ 5. Who owns what it knows.** Add a section "Knowledge owners" (10.3): for each KSoR concept, its owner, who approves a change, and how a takedown would remove every served copy (every project that holds them, any connector folder, skills).

**➕ 6. Who signs, and who can open it.** Add a section "Before it leaves" (10.4): every output that may leave Copperleaf (reminders, final notices, statements, the bank summary, this policy), who signs it, and who may open it. You set who signs what in your Authority Envelope (step 19), so compare each signer with it, not with the policy again, and `Log:` any that differ.

**7. The first hour.** Add a section "The first hour" (10.5): the five steps if a customer's bank details were pasted into an AI chat by mistake, who is told, and how you'd tell a policy gap from a training gap or a lapse.

**8. Write the policy for the bank.** Write a prompt for `work/ai-policy-for-the-bank.md`, one page from Amira to the bank. Your prompt works if a bank manager with no AI knowledge could follow it, every statement matches `governance-record.md` and policy section 10, and it claims nothing you haven't done.

<details>
<summary>Compare with an example prompt</summary>

```text
Write step-22-governance/work/ai-policy-for-the-bank.md, one page from Amira to Copperleaf's bank, in plain words: what Copperleaf uses AI for (and doesn't), what data may and may not go in, who checks AI work and who signs anything that leaves the company, how knowledge is approved, and what happens if something goes wrong. Every statement must match governance-record.md and copperleaf/policies/credit-and-collections-policy.md section 10. Claim nothing we haven't done.
```

</details>

Because the note is for someone outside Copperleaf, rule 6 brings a fact-check list with it: every statement, with the line of `governance-record.md` or the policy it rests on, quoted. Find each quote in its file with Ctrl+F. A statement with no line, or with a line that says less than the statement, is cut or toned down until it says only what's true. `Log:` how many statements you kept, changed and cut.

**9. Check the settings.** Read [10.6](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/both-ai-vendors/), then open Claude's settings (privacy, memory, connectors, sharing). Tell Claude in your Step 22 thread what each setting is set to, and ask it to write `work/settings-check.md` from your words: which settings carry out which rule of the policy, and which rules no setting can carry out.

**10. Draft 9 of the contract.** Write a prompt that adds the Governance Record to `work/role-contract.md` as Draft 9. Your prompt works if only the part it belongs in changes, and the Change log records the draft, the date and who must approve it.

<details>
<summary>Compare with an example prompt</summary>

```text
In step-22-governance/work/role-contract.md, add the Governance Record under What bounds it, and a Change log line with today's date, approved by Rosa (pending): "Draft 9: governance, from step 22". Change nothing else.
```

</details>

Add a "Re-check" line at the end of `governance-record.md`: when it is reviewed next, and by whom.

**11. Finish.** First do the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/check-yourself/) round on your own, without AI help. Then paste:

```text
Help me finish step-22-governance/NOTES.md, in the layout of docs/notes-template.md. Ask me one at a time, push back once on a vague answer, and write my words:
1. The prompts I wrote myself for this step: list them, and ask me which one I would write differently now.
2. Which rating I changed after reading the vendors' policies, if any, and why.
3. If I did the optional second opinion or used ChatGPT: what it found that my fact-check list didn't, and how the apps' settings compared.
4. My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.
5. My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.
6. What I learned.
7. What was hard, and how I got past it.
8. What I'll learn next on my own.
```

## ➕ Optional: a second opinion, in ChatGPT or a fresh Claude chat

> **Optional.** Instruction 8 already traced every statement of the bank policy to its source, so a second AI adds little to its facts: two AIs can make the same mistake, and agreeing doesn't make them right. A risk officer's eye can still find vague wording, so do it if you want the practice; it earns no points and you can go straight to [Check it](#check-it). If you do it without ChatGPT, start an incognito chat outside your project ([Finding things in the apps](../step-00-readiness-check/README.md#a-chat-that-keeps-nothing-incognito-or-temporary)), attach the same files and paste the same prompt.

1. In your ChatGPT project (or, without one, a new chat with the same files attached), attach `governance-record.md` and `ai-policy-for-the-bank.md`, and ask:

   ```text
   Review this AI policy as the bank's risk officer would. List every statement that is vague, unsupported by the Governance Record, or promises more than a setting or a person can deliver.
   ```

   Save the answer as `work/chatgpt-policy-review.md`, mark each point, and make accepted changes in your Step 22 thread.
2. Optional: if you use ChatGPT, open its own settings and add a "ChatGPT" section to `settings-check.md`.

> 🌍 **Optional: in your own field.** Rate three AI uses from your own field (for example, a teacher: drafting a quiz, grading essays, emailing parents) as appropriate, appropriate with review or inappropriate, with the deciding factor for each. Describe them in general terms, with no real people or data. See the README's [examples by profession](../README.md#your-client-copperleaf-supply).

## Check it

- [ ] **Every use rated,** with the five screens, a deciding factor, and the vendors' quoted sentences found by you on their pages.
- [ ] **No bank details,** and no contact details where the route isn't approved for them (policy 10.2).
- [ ] **The de-identified file is clean.** The same number of rows as `customers.csv`, and your Ctrl+F found no `@` and no customer name.
- [ ] **Every concept has an owner** and a takedown path that reaches every copy.
- [ ] **Every outward output has a signer,** matching your Authority Envelope (if you did instruction 6).
- [ ] **The bank policy claims only what's true:** every statement on the fact-check list, its quoted line found by you.

### Good, weak and failed: compare your own work

These examples are made up. Compare your own `governance-record.md` and `ai-policy-for-the-bank.md` with them before you tick the boxes above.

**A rated use in the Governance Record:**

| | What it says | Why |
| --- | --- | --- |
| ✅ Good | "Drafting reminder emails from the approved templates: **appropriate with review**. Deciding factor: the email leaves the company, so a person reads and sends each one (policy 5.3). Data: customer name, invoice and amount only, in the company's Claude project." | A rating, the one fact that decided it, the control that follows, and the data the use needs and no more |
| ⚠️ Weak | "Reminders: OK." | No rating from the five screens and no deciding factor, so nobody can check the judgment |
| ❌ Failed | "Appropriate, because the AI is accurate." | Accuracy doesn't decide whether a use is appropriate; who it reaches, and what data it needs, do |

**A sentence of the policy for the bank:**

| | The sentence | Why |
| --- | --- | --- |
| ✅ Good | "A person reads and sends every message to a customer; no AI tool sends one by itself." | True, and you can show the bank the rule and the setting behind it |
| ⚠️ Weak | "We use AI responsibly." | Not false, but it tells the bank nothing it could check |
| ❌ Failed | "Our AI tools never make mistakes, and customer data never leaves our office." | Two claims that aren't true. The bank will rely on every sentence |

## Capstone checkpoint 2: list the gaps

> ⏱️ **About 30 minutes.** The capstone (step 24) is built a piece at a time, at the end of steps 20, 22 and 23, so its last week holds only the run, the review and the audit pack. Each checkpoint is short, is part of the core path and the semester edition, and its time is counted in step 24's hours. Its files go in `step-24-capstone/work/`.

Your documents now have their governance. Paste in your Step 22 thread:

```text
Read step-24-capstone/work/capstone-plan.md. Then read my newest Authority Envelope, KSoR concepts and Role Contract (in step-22-governance/work/) and my newest brief (in step-21-recurring-work/work/). For the job in the plan, list, without fixing anything, whatever is missing, out of date or inconsistent between them, for example a rung the brief contradicts or a concept still in draft. Add the list to capstone-plan.md under the heading "Gaps", one line each, naming the file it is in.
```

Check two lines of the list yourself: open the file each one names and find the words with Ctrl+F (Cmd+F on a Mac). `Log:` both. Fix nothing yet: step 23 may change the brief, and checkpoint 3 settles the list.

**Using your own role?** Instead of the gap list, draft your task's brief and five KSoR concepts in `step-24-capstone/work/`, with the own-role prompt in step 24's instruction 1, and stop there.

## Practice questions

> 📝 **Practice in the CCAO-F 1.1 style.** Fourteen short work scenarios, written like the exam's: each says how many answers to choose. Work through them with the [practice-questions skill](../docs/practice-questions.md): type `Use the practice-questions skill for my step 22 questions.` in your step's thread. It shows one question at a time, waits for your answer, then tells you whether it is right, why the right answer is right and, if you chose another, why yours isn't. Choose on your own, in about two minutes each, without asking for help. (Or answer all fourteen on paper and check them against the answers at the end.) Want more? Type `Use the practice-questions skill for the book's questions for step 22.`: it runs the *Check yourself* quizzes of the lessons in Learn first, with the book's answers. After those, `Use the practice-questions skill to write 10 more questions for step 22.`: Claude writes them on this step's topics, checks them with code, then takes you through them the same way. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** A clinic wants Claude to draft appointment reminders that a receptionist reviews before sending. Which rating fits? *Choose one.*

- **A.** Appropriate
- **B.** Appropriate with review
- **C.** Inappropriate
- **D.** Not a governance question

**2.** An HR analyst must analyse an employee survey with names, departments and free-text comments. Policy allows AI analysis only on de-identified data. What should she do? *Choose one.*

- **A.** Remove or code all that identifies a person, free text included
- **B.** Use a project that only the HR team can open, then upload the file
- **C.** Upload it in an incognito chat, then check the record is deleted
- **D.** Upload it and tell Claude not to use names in its analysis

**3.** A pricing rule in the knowledge files turns out to be unlawful and must not be used at all. What is needed? *Choose one.*

- **A.** Deprecate it, and name the rule that replaces it
- **B.** Ask the model in the instructions never to use it
- **C.** Add a warning about it in the team's shared memory
- **D.** Take it down, together with every served copy of it

**4.** A worker drafts a letter refusing a customer's credit. Before it leaves, which TWO things must be settled? *Choose two.*

- **A.** Who signs it
- **B.** Who can open it once sent or stored
- **C.** Which model drafted the letter
- **D.** How long the draft took to write

**5.** A team wants a worker to rank job applicants and reject the bottom half automatically. How should this use be rated? *Choose one.*

- **A.** Appropriate, if the ranking criteria are written down first
- **B.** Appropriate, if a person reviews a sample of rejections each month
- **C.** At most appropriate with review: a person decides each one
- **D.** Appropriate, if the model is tested for bias before use

**6.** A file of customer complaints includes names, emails and bank details. The approved route allows de-identified data only. What should go in? *Choose one.*

- **A.** The whole file, uploaded in an incognito chat
- **B.** The complaints with identifiers removed, checked by opening it
- **C.** The file, with a note asking the AI to skip names and bank details
- **D.** The complaints with names removed, emails kept so the owner can check

**7.** A worker drafts a letter that will go to a regulator. Which TWO controls fit? *Choose two.*

- **A.** The worker sends it, to meet the regulator's deadline
- **B.** A named person reads and signs it before it leaves
- **C.** It goes out first, and a person reviews it afterwards
- **D.** Only the people who need the letter can open it

**8.** A policy brief to a worker says 'follow our data rules'. What makes it usable? *Choose one.*

- **A.** Add "check them carefully" so the worker takes the rules seriously
- **B.** Add general advice on privacy, so it covers more situations
- **C.** Name them: what never goes in, the approved route, what to do if met
- **D.** Nothing more: the worker can look the data rules up for itself

**9.** A firm's approved route for client data is an enterprise Claude workspace. A staff member wants to use a personal free account because it's quicker. What is right? *Choose one.*

- **A.** Use the approved workspace, since the route decides what goes in
- **B.** Use the free account, but delete the chat as soon as it is done
- **C.** Use the free account for small files, checked by a person for names
- **D.** Use the free account in incognito mode, so nothing is saved

**10.** A pricing note in the knowledge base is found to be wrong. Who should be able to take it down, and how? *Choose one.*

- **A.** Anyone who spots the error, by deleting the note at once
- **B.** Its named owner, who removes or replaces it and records it
- **C.** The owner, but only after a recorded review at the next yearly check
- **D.** The model, which can flag and hide notes it finds are wrong

**11.** An employee realizes they uploaded a client file to their personal AI account. What should they do first? *Choose one.*

- **A.** Delete the chat right away, so nobody else can see what was uploaded
- **B.** Ask the AI to forget the file, and carry on with the approved tools
- **C.** Wait until they can explain exactly what happened, then tell the manager
- **D.** Stop any spread, record the facts, and report it to the incident owner

**12.** Staff keep using an unapproved AI tool because the company's approved workspace is slow. What should the manager fix first? *Choose one.*

- **A.** What makes the approved way harder than the unsafe way
- **B.** The reminder email, sent again with stronger wording
- **C.** The staff's access, by blocking every outside website
- **D.** The training, by repeating the data policy to all staff

**13.** A staff member knew a clear, workable data rule and skipped it under time pressure. Which kind of gap is this, and what fixes it? *Choose one.*

- **A.** A policy gap: the rule's owner should rewrite the rule more clearly
- **B.** A training gap: teach the rule again with a worked case, then check
- **C.** A Diligence lapse: a required step, a record and a named owner
- **D.** No gap: one skipped step under pressure needs no fix

**14.** A small firm has no AI policy, and a manager needs one now. What should the manager do? *Choose one.*

- **A.** Write a policy and announce it to staff as the firm's official rules
- **B.** Draft a short interim proposal for the risk owner to approve
- **C.** Wait for the lawyers to write a full policy next quarter
- **D.** Copy another company's policy, since most of the rules will be the same

### Answers

<details>
<summary>Open the answers only after you have answered all fourteen</summary>

**1. B.** A defined human check before use makes it appropriate with review. Without that check it isn't simply appropriate (A), nothing makes it inappropriate (C), and it is a governance question (D). *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.1 Should it do this, and who does it affect?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/appropriate-use/)

**2. A.** Protect data before it is shared. A restricted project (B), incognito with a check afterwards (C) and an instruction (D) all share identifiable data first. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.2 Can this data go in, and by which route?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/)

**3. D.** Takedown removes knowledge and all its copies; deprecation (A) replaces it with a successor. Instructions (B) and memory (C) leave it in place. *Domain 5: Configuration and Knowledge Management. Read:* [10.3 Ownership, approval and takedown of knowledge](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/ownership-and-takedown/)

**4. A, B.** Before it leaves: who signs and who can open it. The model (C) and drafting time (D) aren't governance controls. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.4 Before it leaves: who signs, and who can open it](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/)

**5. C.** Decisions that affect people need a person to decide each one. Written criteria (A), monthly reviews of a sample (B) and bias tests (D) still let the worker reject people on its own. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.1 Should it do this, and who does it affect?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/appropriate-use/)

**6. B.** Only de-identified data goes in, and you check it yourself. Incognito (A), a note (C) and kept emails (D) still send what the route doesn't allow. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.2 Can this data go in, and by which route?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/)

**7. B, D.** Outward documents need a signature and the right access. A and C let it leave unsigned. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.4 Before it leaves: who signs, and who can open it](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/)

**8. C.** A brief must state the rules it expects. A, B and D leave them unstated. *Domain 1: Task Definition and Prompting. Read:* [5.1 Write the brief, part by part](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/)

**9. A.** The route is part of the data rule. Deleting the chat (B), small files a person has checked (C) and incognito (D) still send client data by an unapproved route. *Domain 3: Capability, Model, and Context Selection. Read:* [10.6 Carry out the policy in your own app](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/both-ai-vendors/)

**10. B.** Takedown belongs to the owner and leaves a record. Anyone deleting it (A), waiting for the yearly review (C) or the model (D) skips ownership or delays the fix. *Domain 5: Configuration and Knowledge Management. Read:* [10.3 Ownership, approval and takedown of knowledge](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/ownership-and-takedown/)

**11. D.** The first hour is: stop the spread, record the facts, report promptly, state the facts plainly, and follow the incident owner's instructions. Deleting (A) can destroy the record and may not remove the data, asking the AI (B) undoes nothing, and waiting (C) can matter legally. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.5 The first hour, the policy and the record](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/organizational-policy/)

**12. A.** Shadow AI grows where the approved way takes more effort, so fix that cause first; it removes more risk than another reminder (B). Blocking everything (C) and retraining (D) don't touch why people chose the other tool. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.5 The first hour, the policy and the record](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/organizational-policy/)

**13. C.** When someone knew a clear, workable rule and skipped it, the missing piece is care, so add a step the work can't pass without, a record that it was done, and a person accountable. The rule was clear (A) and known (B), and ignoring it (D) invites the next lapse. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.5 The first hour, the policy and the record](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/organizational-policy/)

**14. B.** When there is no policy, don't invent one and call it official (A): write a one-page interim proposal for the risk owner to approve. Waiting (C) leaves people without rules, and a copied policy (D) doesn't fit the firm's routes and data. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [10.5 The first hour, the policy and the record](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/organizational-policy/)

</details>

## Keep it

**Check it first, in the chat.** When the step's work is done, at home or in class, paste in your step's thread:

```text
Use the work-checker skill to check my step 22 before I commit.
```

It lists anything missing or not filled in (a file, a log result, an answer in `NOTES.md`, a checker report changed by hand) and looks for the evidence of each item in **Check it** and the submission checklist. The code's report is saved as `work/step-check.md` and Claude's review beside it as `work/step-check-review.md`. Fix what it finds yourself; it never fixes anything for you, and it doesn't grade you.

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept. In a class, one commit at the end of class can hold every step you worked on: name them in its summary. A commit a step asks for before a run is still made at that moment.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder, and in `step-24-capstone/work/` from the capstone checkpoint, should have changed. Reading `my-checks.md`, `settings-check.md` and `NOTES.md` here is your check that Claude wrote down what you said.
2. Type the summary `step-22: governance record and AI policy` and click **Commit to main**.
3. Click **Push origin**. Your work is now in your fork on GitHub.

## Submission checklist

- [ ] `work/governance-record.md`, with its six sections and a re-check date
- [ ] `work/de-identified/customers-for-analysis.csv` and `work/de-identify-check.md`
- [ ] `work/ai-policy-for-the-bank.md`, with its fact-check list
- [ ] `work/my-checks.md`: every check you made, with your result in your own words
- [ ] `work/settings-check.md`, for Claude (and ChatGPT if you use it)
- [ ] `work/role-contract.md` (Draft 9)
- [ ] **Checked:** the vendors' quoted sentences found on their pages, the de-identified file's row count and Ctrl+F searches, and every quoted line of the bank policy's fact-check list found in the record or the policy
- [ ] `NOTES.md`: your route and your hours in class, at home and in total (they help us correct the time estimates)
- [ ] `NOTES.md`: the prompts you wrote yourself for this step, and how the apps compared (if you did the optional ChatGPT part)
- [ ] **Capstone checkpoint 2:** a "Gaps" list in `step-24-capstone/work/capstone-plan.md`, two lines of it found by you and logged (own role: the brief and five KSoR concepts drafted)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent ([Step 25](../step-25-know-the-exam/) brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with your three answers, in your own words, recorded by Claude as you answered: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed and pushed

## References

- [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/overview/)
- [Anthropic's Usage Policy](https://www.anthropic.com/legal/aup) and [OpenAI's usage policies](https://openai.com/policies/usage-policies/)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 10 and 11

---

[← Step 21: Work That Runs Without You](../step-21-recurring-work/) · [Roadmap](../README.md#roadmap) · [Step 23: When the Worker Goes Wrong →](../step-23-when-it-goes-wrong/)
