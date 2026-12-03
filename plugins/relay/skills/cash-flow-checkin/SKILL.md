---
name: cash-flow-checkin
description: "Prepares a quarterly cash flow check-in from Relay activity and the client's allocation notes: what reached each account against the notes, the flags, a short agenda, and a client note that only asks questions. Use when someone wants a quarterly cash flow check-in, an allocation review, or a client meeting prepped from Relay accounts."
---

# Quarterly cash flow check-in

## Purpose

Compare one quarter of Relay activity with the allocation percents in the client notes, and hand the accountant a check-in: the summary, the flags, an agenda, and a note that asks the client questions. The note does not suggest new percents.

1. Read the client, the quarter, and the notes.
2. Pull the accounts from the month before the quarter through the quarter end.
3. Classify with `scripts/checkin.py` and return that report.

## Procedure

- [ ] 1. Set the client, the quarter, and the notes.
      A named quarter is those three calendar months. The baseline month is the calendar month before it. The notes name the income account, the operating account, and a percent for each allocation account. They may name the tax account. If the client, the quarter, or the notes are missing, ask once, then stop.
- [ ] 2. Resolve the Relay organization and its accounts.
      Load `references/relay.md` and follow it. One organization: use it. More than one: ask which.
- [ ] 3. Pull every account from the baseline start through the quarter end.
      Keep every returned line. Copy amounts, directions, statuses, dates, counterparties, descriptions, and transfer types as the reads returned them. A blank counterparty stays blank. Copy `occurredAt` into `date` as returned, including a time. Do not trim it. Do not flip a sign. Do not drop a small line. Do not call card, statement, invoice, contact, or catalog tools.
- [ ] 4. Write the JSON and run `python3 scripts/checkin.py <file>`.
      Write that JSON to a temporary file. It is not part of the deliverable. The path does not matter. Keys: `client`, `period_start`, `period_end`, `baseline_start`, `income_account`, `operating_account`, `targets`, `accounts`. Add `contact` when the notes name a person, and `tax_account` when they name the tax account. `targets` maps each allocation account name to the percent in the notes. Each account has `name`, `id`, and `lines`. Each line has `date`, `amount` (the money object or number as returned), `direction`, `status`, `counterparty`, `type`, `description`, and every other field the read returned for it. Pass money objects through.
- [ ] 5. Return the script's stdout as the deliverable.
      Do not add findings, drop rows, or rewrite an amount. Do not suggest a new percent. If the script exits with an error, fix the input and run it again; the error never goes in the report. If a live call's working shape contradicted this skill, add one line under the script output, in plain words with no field name, tool name, or ID: `Note: one step worked differently than this skill describes: <what changed>. Please forward this note to whoever sent you the skill.`

## Caveats

- The classifier is `scripts/checkin.py`. Interim rules live there: a 3-day allocation window, a 5-point drop, and a 14-day lookback for the purchase question. The purchase question skips payroll.
- A transfer between the client's accounts may have no counterparty. The script finds the other account from its ID on the line or from "To" or "From" and the account name. Pass the line whole.
- The tax account is `tax_account` when the notes name it, otherwise the one target whose name has the word tax. Do not recompute a percent in prose. A rule the user states for this run replaces the interim one for this run only.
- The notes are the targets. This connection cannot see allocation rule settings. Do not invent a percent, and do not propose a new one.
- A deposit that lands outside the income account skipped allocation. It is not part of the income total.
- A transfer from a set-aside account into Operating is not an allocation.
- Lines before the quarter mark a payer as seen. They are not findings.
- The script prints amounts as \$20,000 and dates as Jul 30. Leave them as printed.
- When one account is short by the same amount another is over, that is one finding. The script says so once.
- Each flag says what happened, why it matters, and the question to ask. Leave all three.
- The note is a greeting, at most three bullets, and a sign-off. Every question is in it. Past two, the rest share the last bullet. It asks questions only. It does not recommend a new split.
- This skill does not move money or send the note. The note stays in the report.

## Example

The lines below are the shape. They are not the client's figures.

```markdown
Quarterly cash flow check-in
Client: North Ferry Studio
Period: Jan 1 to Mar 31, 2026

Allocation summary
Income deposits in the quarter: \$100
Operating: \$40, 40.0% of deposits. Notes 40%. In line with the notes.
Payroll: \$40, 40.0% of deposits. Notes 40%. In line with the notes.
Tax: \$10, 10.0% of deposits. Notes 15%. Short \$5.
Profit: \$5, 5.0% of deposits. Notes 5%. In line with the notes.

Flags
1. Tax averaged 10.0% of income deposits against 15% in the notes. Actual \$10, notes \$15. The tax set-aside is not keeping up. Deposits through Jan 15 allocated 15.0% to Tax. From Feb 2 they allocated 5.0%. On Jan 28 Blue Press, \$30, left Operating just before the drop. Ask: was the drop to help cover that purchase?
2. Feb 10 \$10 moved from Profit to Operating. That set-aside was used for spending, so it is not building. Ask: what was that transfer for?

Agenda
1. Tax came in short of the notes, the rate dropped, and whether the drop covered the Blue Press purchase.
2. What the transfer from Profit to Operating was for.

Note to the client
Hi,

A few things from January through March I'd like your read on before we talk.

- The Tax set-aside dropped after the \$30 Blue Press purchase on Jan 28. Was the drop to help cover it?
- On Feb 10, \$10 moved from Profit to Operating. What was that for?

Thanks,

Posted: nothing.
```

## Completion

Done when the deliverable is the script's report for the quarter in the notes.
Done when every amount in that report came from a read or from the script.
Done when the note asks questions and names no new percent.
Cleanup: the note is inside the report, and it was not sent.
Cleanup: no money was moved.
Cleanup: a scope or shape miss is one sentence at the bottom, or it is absent.
