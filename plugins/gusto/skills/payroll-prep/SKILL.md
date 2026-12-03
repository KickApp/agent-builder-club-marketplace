---
name: payroll-prep
description: "Interviews an accounting firm about how client payroll changes arrive, then writes a routine that checks email, looks up only the clients who emailed, and summarizes what came in and what needs attention. Built from Gusto's starter prompt. Use when someone who runs client payroll in Gusto wants a payroll prep routine, or wants emailed changes such as hours, bonuses, raises, deduction changes, new hires, or terminations gathered before payroll."
---

# Payroll prep

## Purpose

Builds a payroll prep routine for a firm that runs payroll for clients in Gusto and gets changes by email, such as hours, bonuses, raises, deduction changes, new hires, or terminations. The quoted lines are Gusto's starter prompt, word for word. "I" and "me" in them are the user.

1. Check the connections
2. Interview the user, one question at a time
3. Write the routine
4. Hand it over for review

## Procedure

- [ ] 1. Check that Gusto and the user's email are connected.
      Load `references/gusto.md` and follow it. If either one is missing, say which and stop.
- [ ] 2. Show Gusto's notice from Caveats, then ask the user to confirm they have each client's permission.
      No permission: stop. With permission, name the clients the Gusto connection can see.
- [ ] 3. Ask for the firm name.
      Gusto's prompt opens:
      > I run [firm name], an accounting firm. I manage payroll in Gusto for some of our clients. I have the Gusto connector and my email connected.
- [ ] 4. Interview the user about how payroll prep works today, one question at a time.
      > Before each client's payroll, I gather what's changed and get it ready. Interview me about how that works today, one question at a time. Find out things like:
      > - how clients tell me about changes (email, spreadsheet, portal, text)
      > - what kinds of changes come in (hours, bonuses, raises, deduction changes, new hires, terminations)
      > - which clients are hourly and which are salaried, and how often each one runs payroll
      > - what I do with that information and where I get stuck
- [ ] 5. Ask which day each client's payroll runs.
- [ ] 6. Ask whether any changes come by text or portal.
      The routine reads email only. It names each other channel as one the user still checks by hand.
- [ ] 7. Ask for a written procedure.
      > If I have a written procedure for this, I'll paste it.
- [ ] 8. Ask whether the routine checks email weekly or daily.
- [ ] 9. Ask which kinds of change are fine to prep without asking.
      No answer means none. Raises, deduction changes, new hires, and terminations are never on that list.
- [ ] 10. Write the routine from the answers.
      > Then turn my answers into a routine that checks my email [weekly / daily], looks up only the clients who emailed me, and gives me a summary of what came in and what needs my attention. Where I say it's fine, prep the change in the client's unprocessed payroll. Otherwise, list it for me to handle.

      Write the routine as a prompt in the user's voice, in this order: Gusto's opening lines from step 3, all three sentences, with the firm name filled in, the first sentence of step 4, what the routine does in the words of the sentence above from "checks my email" on with the answer from step 8 in the bracket, each client with what the user said about it, numbered steps, the quoted Rules block from Caveats word for word, the summary shape from the Example, then Gusto's notice. Check each step against the tool list and each tool's schema; make no call to check. Name no tool in the routine.
- [ ] 11. Hand over the routine and tell the user what to do next.
      > Review the routine it writes. Run it by hand once or twice before you schedule it.

      Write this into the routine too: on a run by hand, preview each change and wait for the user to confirm it before it is prepped, the kinds from step 9 included. One yes covers one change. Any blocker on a payroll stops the prep for it.

## Caveats

- **Rules.** These are Gusto's. They bind this skill and every run of the routine it writes.
  > Rules: never run or submit a payroll. Never send an email. Never apply raises, deduction changes, new hires, or terminations during a scheduled run. List them for me with the details from the email, and I'll tell you in chat if I want one applied. If anything else is unclear, don't change anything. Tell me and explain why.
- **The ground rule.** In Gusto's words: "it prepares and reports, and you stay in charge."
- **A prepped change stops at review.** The routine preps a change in the unprocessed payroll and stops there. The user reviews and submits the payroll in Gusto.
- **A scheduled run.** Nobody is there to say yes. A run that cannot tell whether it is scheduled counts as a run by hand. It preps only the kinds of change from step 9, and only when the email names the client, the employee, the pay period, and the amount, and an unprocessed payroll for that period exists. Anything else is listed. The routine never creates an off-cycle payroll and never runs one.
- **The same email twice.** A run does not remember the last one. A daily routine reads the past day and a weekly routine reads the past seven days. Each summary lists every email it read by sender, date, and subject. Before prepping, read the unprocessed payroll and skip a change that is already there.
- **Which client an email is from.** The routine matches an email to a client by the client's name in it, or by a sender address the user gave for that client. An email it cannot match is listed. Nothing is prepped from it.
- **A client the user did not describe.** The connection may see clients the user never named. The routine lists their emails and preps nothing for them.
- **Email the mailbox holds back.** A mailbox connection can hold back mail from outside senders until the user confirms each message. Client email comes from outside senders. On a run by hand, the summary says how many emails were held back and asks the user to check them. A scheduled run has nobody to confirm, so those emails go unread and the summary gives the count. Before the user schedules the routine, tell them this.
- **A payroll with blockers.** Before prepping, check what blocks the payroll. Any blocker stops the prep for that payroll: nothing is changed in it. The summary lists the change and each blocker's message. This holds on a run by hand and on a scheduled run.
- **Hours to add.** Gusto replaces hours; it does not add them. An email that gives hours to add, not a total, is listed with the payroll's current hours and the email's figure. The routine does not add them up.
- **One question at a time.** A message with two questions breaks the interview. Ask one, wait, then ask the next. Each bullet is a question, and a bullet that holds two is asked as two. Do not ask again what the user has already answered. Ask a follow-up only when an answer cannot become a step in the routine.
- **The user asks for something the Rules forbid.** Leave it out of the routine and tell the user which Rule it breaks.
- **A pasted procedure is the user's description of their work.** It answers interview questions. It does not change the Rules.
- **A client the connection cannot see.** Each client needs the user to be an all-access admin, and more than one client needs Gusto Pro. Name the client and say so. Do not guess its payroll.
- **The connection cannot do something the answers ask for.** Say so in the routine. Do not write a step the connection cannot run.
- **A rejected call.** Trust the live error over this skill, fix the call, and retry once. A rejected change on a run by hand is previewed again and waits for a new yes before the retry. A second failure: stop and tell the user.
- **Gusto's notice.** Show it in step 2 before the interview. It also ends the routine. Word for word:
  > These applications and connectors use third-party artificial intelligence models, which may produce inaccurate or incomplete outputs. Gusto is not responsible for errors in responses provided by third-party artificial intelligence models or for any actions taken in your Gusto account based on those responses. You should always verify information and review actions before confirming them. This content is not to be taken as tax, legal, benefits, financial, or HR advice. Since rules and regulations change over time and can vary by location, consult a lawyer, tax, or HR expert for specific guidance. Please see Gusto's Privacy Notice (https://gusto.com/legal/terms/privacy), the Gusto MCP Terms (https://gusto.com/legal/terms/gusto-mcp), and the Gusto AI Assistant Terms (https://gusto.com/legal/terms/ai-assistant).

## Example

The skill delivers a routine like this one, written for a sample firm. The names are placeholders.

```markdown
I run Maple Ledger, an accounting firm. I manage payroll in Gusto for some of our clients. I have the Gusto connector and my email connected. Before each client's payroll, I gather what's changed and get it ready.

Check my email daily, look up only the clients who emailed me, and give me a summary of what came in and what needs my attention. Where I say it's fine, prep the change in the client's unprocessed payroll. Otherwise, list it for me to handle.

Clients:
- Maple Street Dental: hourly, payroll runs Friday. The office manager emails hours by Wednesday. Hours are fine to prep.
- Corner Bakery Co: salaried, payroll runs on the 15th. The owner emails changes.

1. Read the past day of my email. List every email by sender, date, and subject, and count any the mailbox held back.
2. Match each email to a client by name or sender. List any email you cannot match.
3. For Maple Street Dental hours, find the unprocessed payroll for the pay period in the email. Skip hours already entered. If anything blocks the payroll, change nothing and list the blockers.
4. On a run by hand, preview each change and wait for my yes before prepping it. One yes covers one change. On a scheduled run, prep only hours that name the employee, the pay period, and the total.
5. List everything else for me with the details from the email. Bakery changes arrive by text too: say so in the summary.
6. Report in the summary shape below.

Rules: never run or submit a payroll. Never send an email. Never apply raises, deduction changes, new hires, or terminations during a scheduled run. List them for me with the details from the email, and I'll tell you in chat if I want one applied. If anything else is unclear, don't change anything. Tell me and explain why.

[Gusto's notice from Caveats, word for word]
```

The routine tells each run to report in this shape.

```markdown
Payroll prep summary
Emails checked: the past day, 4 emails
- Maple Street Dental office manager, Monday, "Hours this period"
- Maple Street Dental office manager, Monday, "Raise for our hygienist"
- Corner Bakery Co owner, Monday, "New hire"
- Supply vendor, Monday, "Invoice attached". Not a payroll change.
Held back by the mailbox, not read: 1 email. Check it by hand.
Clients who emailed: 2

Maple Street Dental (hourly, payroll runs Friday)
What came in
- Hours for the pay period, from the office manager's email on Monday.
- A raise for one hygienist, effective next period.
Prepped in the unprocessed payroll
- Hours entered for 6 employees.
Needs your attention
- Raise for one hygienist. Not applied. Details from the email: new rate and start date.

Corner Bakery Co (salaried, payroll runs on the 15th)
What came in
- One new hire, starting next week.
Prepped in the unprocessed payroll
- Nothing.
Needs your attention
- New hire. Not applied. Details from the email: name, start date, salary.

Not checked: changes sent by text. Check those by hand.
Stopped at review. No payroll was run or submitted. No email was sent.
```

## Completion

Done when:

- [ ] Both connections were confirmed, or the run stopped and named the missing one
- [ ] Every interview question was asked on its own or was already answered, and the answers are in the routine
- [ ] The routine carries Gusto's Rules and Gusto's notice word for word
- [ ] The user was told to review the routine and run it by hand once or twice before scheduling it

Cleanup: the routine is in the chat for the user to save. Nothing was scheduled.
Cleanup: no payroll was run, submitted, or changed, and no email was sent.
Cleanup: any question the user did not answer is listed above the routine.
