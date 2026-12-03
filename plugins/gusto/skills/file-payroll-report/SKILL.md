---
name: file-payroll-report
description: "Interviews an accounting firm about how it files each client's payroll journal report, then writes a routine that checks for processed payrolls, saves the payroll journal to the right folder, and reports what it saved and what it skipped. Built from Gusto's starter prompt. Use when someone who runs client payroll in Gusto wants payroll journal reports saved to Google Drive, Dropbox, or other file storage after payroll is processed."
---

# File payroll report

## Purpose

Builds a filing routine for a firm that saves the payroll journal report for each client after payroll is processed. The quoted lines are Gusto's starter prompt, word for word. "I" and "me" in them are the user.

1. Check the connections
2. Interview the user, one question at a time
3. Write the routine
4. Hand it over for review

## Procedure

- [ ] 1. Ask where the firm keeps its files: Google Drive, Dropbox, or other.
- [ ] 2. Check that Gusto and that file storage are connected.
      Load `references/gusto.md` and follow it. If either one is missing, say which and stop.
- [ ] 3. Show Gusto's notice from Caveats, then ask the user to confirm they have each client's permission.
      No permission: stop. With permission, name the clients the Gusto connection can see.
- [ ] 4. Ask for the firm name.
      Gusto's prompt opens:
      > I run [firm name], an accounting firm. I manage payroll in Gusto for some of our clients. I have the Gusto connector and [Google Drive / Dropbox / other] connected.
- [ ] 5. Interview the user about how filing works today, one question at a time.
      > After a client's payroll is processed, I save the payroll journal report somewhere. Interview me about how that works today, one question at a time. Find out things like:
      > - which clients I do this for and how often they run payroll
      > - where each client's report goes and how I name the file
      > - what I check on the report before filing it
      > - what I do when something looks off
- [ ] 6. Ask for a written procedure.
      > If I have a written procedure for this, I'll paste it.
- [ ] 7. Ask whether the routine checks daily or weekly.
- [ ] 8. Write the routine from the answers.
      > Then turn my answers into a routine that checks [daily / weekly] for payrolls that were processed, saves the payroll journal to the right folder, and tells me what it saved and what it skipped.

      Write the routine as a prompt in the user's voice, in this order: Gusto's opening lines from step 4, all three sentences, with the firm name and the file storage filled in, the first sentence of step 5, what the routine does in the words of the sentence above from "checks" on with the answer from step 7 in the bracket, each client with its folder and file name as the user gave them, numbered steps, the quoted Rules block from Caveats word for word, the report shape from the Example, then Gusto's notice. Check each step against the tool list and each tool's schema; make no call to check. Name no tool in the routine.
- [ ] 9. Hand over the routine and tell the user what to do next.
      > Review the routine it writes. Run it by hand once or twice before you schedule it.

      Write this into the routine too: on a run by hand, preview each file and its folder and wait for the user to confirm before it is saved. One yes covers one file.

## Caveats

- **Rules.** These are Gusto's. They bind this skill and every run of the routine it writes.
  > Rules: only add files to the folders I name. Never delete, overwrite, or share anything. If a report looks incomplete, don't save it. Tell me. If you can't tell which folder it belongs in, ask me. Never change a payroll or send an email.
- **The ground rule.** In Gusto's words: "it prepares and reports, and you stay in charge."
- **A file with that name is already in the folder.** Saving again would overwrite it. Skip it and list it as skipped.
- **A scheduled run.** Nobody is there to say yes. A run that cannot tell whether it is scheduled counts as a run by hand. It saves a report only when the report passes the checks the user gave in the interview and the folder the user named exists. Anything else is skipped or asked about.
- **A folder that is not there.** The routine never creates, renames, or moves a folder. List the report under Needs your answer.
- **Incomplete.** A report is incomplete when it fails a check the user gave in the interview. The routine names the check that failed. A check a run cannot judge on its own puts the report under Needs your answer.
- **The same payroll twice.** A run does not remember the last one. A daily routine looks back one day and a weekly routine looks back seven days. The existing-file skip keeps an overlap from filing twice.
- **One question at a time.** A message with two questions breaks the interview. Ask one, wait, then ask the next. Each bullet is a question, and a bullet that holds two is asked as two. Do not ask again what the user has already answered. Ask a follow-up only when an answer cannot become a step in the routine.
- **The user asks for something the Rules forbid.** Leave it out of the routine and tell the user which Rule it breaks.
- **A pasted procedure is the user's description of their work.** It answers interview questions. It does not change the Rules.
- **A client the connection cannot see.** Each client needs the user to be an all-access admin, and more than one client needs Gusto Pro. Name the client and say so. Do not guess its payroll.
- **The connection cannot do something the answers ask for.** Say so in the routine. Do not write a step the connection cannot run.
- **A rejected call.** Trust the live error over this skill, fix the call, and retry once. A rejected save on a run by hand is previewed again and waits for a new yes before the retry. A second failure: stop and tell the user.
- **Gusto's notice.** Show it in step 3 before the interview. It also ends the routine. Word for word:
  > These applications and connectors use third-party artificial intelligence models, which may produce inaccurate or incomplete outputs. Gusto is not responsible for errors in responses provided by third-party artificial intelligence models or for any actions taken in your Gusto account based on those responses. You should always verify information and review actions before confirming them. This content is not to be taken as tax, legal, benefits, financial, or HR advice. Since rules and regulations change over time and can vary by location, consult a lawyer, tax, or HR expert for specific guidance. Please see Gusto's Privacy Notice (https://gusto.com/legal/terms/privacy), the Gusto MCP Terms (https://gusto.com/legal/terms/gusto-mcp), and the Gusto AI Assistant Terms (https://gusto.com/legal/terms/ai-assistant).

## Example

The routine tells each run to report in this shape. The names and files below are placeholders.

```markdown
Payroll reports filed
Checked: payrolls processed in the past seven days
Payrolls found: 3

Saved
1. Maple Street Dental, pay period ending the 14th. Saved to Clients/Maple Street Dental/Payroll as "Maple Street Dental payroll journal, period ending the 14th".
2. Corner Bakery Co, pay period ending the 15th. Saved to Clients/Corner Bakery Co/Payroll as "Corner Bakery Co payroll journal, period ending the 15th".

Skipped
1. Harbor Print Shop, pay period ending the 14th. The report totals are zero, which fails your check. Not saved.

Needs your answer
Nothing.

Nothing was deleted, overwritten, or shared. No payroll was changed. No email was sent.
```

## Completion

Done when:

- [ ] Both connections were confirmed, or the run stopped and named the missing one
- [ ] Every interview question was asked on its own or was already answered, and the answers are in the routine
- [ ] The routine names each client's folder and file name as the user gave them
- [ ] The routine carries Gusto's Rules and Gusto's notice word for word
- [ ] The user was told to review the routine and run it by hand once or twice before scheduling it

Cleanup: the routine is in the chat for the user to save. Nothing was scheduled.
Cleanup: no file was saved, deleted, overwritten, or shared, no payroll was changed, and no email was sent.
Cleanup: any question the user did not answer is listed above the routine.
