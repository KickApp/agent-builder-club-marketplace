# Relay Cash Flow Check-in

Built by [Kick](https://kick.co) for firms that keep client cash in
[Relay](https://relayfi.com).

## Install

```text
/plugin marketplace add KickApp/agent-builder-club-marketplace
/plugin install relay@agent-builder-club
```

This plugin bundles no server. Connect Relay from Claude's connector directory first:
search for Relay, sign in, and choose the business to share.

## What it does

- `cash-flow-checkin`: reads one quarter of Relay activity against the allocation
  percents in the client's notes. You get a summary of what reached each account, the
  flags, a short agenda, and a note to the client that only asks questions.

Say things like "prep the quarterly cash flow check-in for North Ferry Studio for Q1".

## What you need

A notes file for the client that names the income account, the operating account, and the
allocation percent for each other account. The connection cannot see Relay's allocation
rule settings, so the notes are the targets.

## Safety

Every call is a read. It never moves money and never sends the note: the note stays in
the report for you to review and send yourself. It does not suggest new percents. Every
amount comes from Relay or from the skill's script, never from arithmetic in the chat.

## Feedback

Questions and corrections: support@kick.co
