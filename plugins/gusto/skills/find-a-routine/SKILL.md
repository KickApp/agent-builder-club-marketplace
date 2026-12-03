---
name: find-a-routine
description: "Interviews an accounting firm about its week, picks the two or three repeated tasks AI could take on, says for each what the Gusto connector can and cannot do, and writes the routine when one is a good fit. Built from Gusto's starter prompt. Use when someone who uses Gusto for client payroll is not sure where to start with AI, or asks which of their recurring tasks could become a routine."
---

# Find a routine

## Purpose

Finds a first routine for anyone at a firm who isn't sure where to start. The quoted lines are Gusto's starter prompt, word for word. "I" and "me" in them are the user.

1. Check the connection
2. Interview the user about their week, one question at a time
3. Pick the best two or three candidates and assess each one
4. Write the routine for a good fit

## Procedure

- [ ] 1. Check that Gusto is connected.
      Load `references/gusto.md` and follow it. If it is missing, say so and stop.
- [ ] 2. Show Gusto's notice from Caveats, then ask the user to confirm they have each client's permission.
      No permission: stop. With permission, name the clients the Gusto connection can see.
- [ ] 3. Ask for the firm name.
      Gusto's prompt opens:
      > I run [firm name], an accounting firm, and I use Gusto for our clients' payroll. I have the Gusto connector connected.
- [ ] 4. Interview the user about their week, one question at a time.
      > I want to find tasks I do over and over that AI could take on. Interview me, one question at a time, about my week:
      > - what I do for clients on a regular schedule
      > - which tasks involve copying information from one place to another
      > - which ones I dread or put off
      > - how long each takes me
- [ ] 5. Pick the candidates and assess each one.
      > Then pick the best two or three candidates. For each, tell me honestly whether the Gusto connector can do it, which parts it can do and which I would still do myself, and what I would need to connect. If it's a good fit, write the routine for me.

      Check what the connector can do against the tools this session has, per `references/gusto.md`. Name the tasks not picked in one line.
- [ ] 6. Write the routine for each good fit.
      Write each routine as a prompt in the user's voice, in this order: Gusto's opening lines from step 3, both sentences, with the firm name filled in, what the routine does and when, numbered steps, the quoted Rules block from Caveats word for word, then Gusto's notice. Name no tool in the routine.
- [ ] 7. Hand over the routine and tell the user what to do next.
      > Review the routine it writes. Run it by hand once or twice before you schedule it.

## Caveats

- **Rules.** These are Gusto's. They bind this skill and every run of a routine it writes.
  > Rules: never submit a payroll or send a message for me without asking. If you aren't sure the connector can do something, say so.
- **The ground rule.** In Gusto's words: "it prepares and reports, and you stay in charge."
- **A good fit.** The connector can do the repeated part of the task with the connections the user has now. When it can do only the first part, the routine covers that part and says what the user still does.
- **No good fit.** None of the candidates suits the connector. Say so, name what the user would still do by hand, and write no routine.
- **A routine that changes something in Gusto.** It shows the change and waits for the user's yes each time. One yes covers one change.
- **A task that starts from a connection the user does not have.** It is not a good fit yet. Name the connection the user would need and write no routine for it.
- **One question at a time.** A message with two questions breaks the interview. Ask one, wait, then ask the next. Each bullet is a question, and a bullet that holds two is asked as two. Do not ask again what the user has already answered. Ask a follow-up only when an answer cannot become a step in the routine.
- **The user asks for something the Rules forbid.** Leave it out of the routine and tell the user which Rule it breaks.
- **A client the connection cannot see.** Each client needs the user to be an all-access admin, and more than one client needs Gusto Pro. Name the client and say so.
- **A rejected call.** Trust the live error over this skill, fix the call, and retry once. A second failure: stop and tell the user.
- **Gusto's notice.** Show it in step 2 before the interview. It also ends each routine. Word for word:
  > These applications and connectors use third-party artificial intelligence models, which may produce inaccurate or incomplete outputs. Gusto is not responsible for errors in responses provided by third-party artificial intelligence models or for any actions taken in your Gusto account based on those responses. You should always verify information and review actions before confirming them. This content is not to be taken as tax, legal, benefits, financial, or HR advice. Since rules and regulations change over time and can vary by location, consult a lawyer, tax, or HR expert for specific guidance. Please see Gusto's Privacy Notice (https://gusto.com/legal/terms/privacy), the Gusto MCP Terms (https://gusto.com/legal/terms/gusto-mcp), and the Gusto AI Assistant Terms (https://gusto.com/legal/terms/ai-assistant).

## Example

The assessment comes back in this shape. The tasks and times below are placeholders.

```markdown
Your best candidates

1. Checking which clients have a payroll due this week (about 40 minutes every Monday)
Can the Gusto connector do it: yes.
It can do: list each client's upcoming payroll and its deadline.
You would still do: decide which client to work on first.
You would need to connect: nothing else.
Good fit. The routine is below.

2. Copying new hire details from client emails into Gusto (about 20 minutes per hire)
Can the Gusto connector do it: partly.
It can do: look up whether the employee is already in Gusto.
You would still do: enter the new hire and confirm the details with the client.
You would need to connect: your email.
Not a good fit yet. No routine written.

3. Sending clients a reminder to approve hours
Can the Gusto connector do it: I am not sure the connector can see which hours are waiting for approval.
You would still do: send the reminder. A routine never sends a message for you without asking.
Not a good fit. No routine written.
```

The routine for a good fit follows the assessment, in the order from step 6. The firm below is a placeholder.

```markdown
I run Maple Ledger, an accounting firm, and I use Gusto for our clients' payroll. I have the Gusto connector connected.

Every Monday at 8am, check which of my clients have a payroll due this week and tell me what each one needs before its deadline.

1. Look up the payrolls due in the next 7 days for every client this connection can see.
2. For each one, show the client, the pay date, the deadline to submit, and anything Gusto says is blocking it.
3. Sort the list by deadline, soonest first.
4. Change nothing in Gusto. If a client's payrolls can't be read, name the client and say why.

Rules: never submit a payroll or send a message for me without asking. If you aren't sure the connector can do something, say so.

These applications and connectors use third-party artificial intelligence models, which may produce inaccurate or incomplete outputs. Gusto is not responsible for errors in responses provided by third-party artificial intelligence models or for any actions taken in your Gusto account based on those responses. You should always verify information and review actions before confirming them. This content is not to be taken as tax, legal, benefits, financial, or HR advice. Since rules and regulations change over time and can vary by location, consult a lawyer, tax, or HR expert for specific guidance. Please see Gusto's Privacy Notice (https://gusto.com/legal/terms/privacy), the Gusto MCP Terms (https://gusto.com/legal/terms/gusto-mcp), and the Gusto AI Assistant Terms (https://gusto.com/legal/terms/ai-assistant).
```

## Completion

Done when:

- [ ] The Gusto connection was confirmed, or the run stopped and said it is missing
- [ ] Every interview question was asked on its own or was already answered
- [ ] Two or three candidates each say what the connector can do, what the user still does, and what to connect
- [ ] Each routine written carries Gusto's Rules and Gusto's notice word for word
- [ ] The user was told to review the routine and run it by hand once or twice before scheduling it

Cleanup: the assessment and any routine are in the chat for the user to save. Nothing was scheduled.
Cleanup: no payroll was submitted or changed, and no message was sent.
Cleanup: anything the skill was not sure the connector can do is said in the assessment.
