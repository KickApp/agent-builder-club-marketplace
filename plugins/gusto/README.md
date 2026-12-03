# Gusto Starter Skills

Built by [Kick](https://kick.co) from Gusto's starter prompts, for firms that run client
payroll in [Gusto](https://gusto.com).

## Install

```text
/plugin marketplace add KickApp/agent-builder-club-marketplace
/plugin install gusto@agent-builder-club
```

This plugin bundles no server. Connect Gusto from Claude's connector directory first:
search for Gusto, sign in, and choose the companies and permissions to share. Gusto's
guide: https://support.gusto.com/article/250715155353740/connect-gusto-to-chatgpt-claude-and-slack

`payroll-prep` also needs your email connected. `file-payroll-report` also needs Google
Drive, Dropbox, or the other file storage you name. `find-a-routine` needs Gusto only.

## What it does

Each skill interviews you about how the work happens today, one question at a time, then
writes a routine. Review the routine and run it by hand once or twice before you schedule
it.

- `payroll-prep`: gathers the hours, bonuses, raises, deduction changes, new hires, and
  terminations your clients email you, preps the kinds you approve in the unprocessed
  payroll, and lists the rest.
- `file-payroll-report`: saves each processed payroll's journal into the client's folder,
  after checking it is complete and not already filed.
- `find-a-routine`: finds the two or three repeated tasks a routine could take on, says
  honestly what the Gusto connector can and cannot do for each, and writes the routine for
  a good fit.

Say things like "help me prep client payroll from email", "file this week's payroll
journals", or "which of my weekly tasks could become a routine".

## Who can use it

You are an all-access admin on each client you include, and you have each client's
permission to share payroll data with an AI tool. Working across more than one client
needs Gusto Pro.

## Safety

It never runs or submits a payroll: you submit in Gusto. It never sends an email. The
filing routine only adds files to the folders you name and never deletes, overwrites, or
shares one. On a run by hand, every change is previewed and waits for your yes. One yes
covers one change.

Some mailboxes hold back email from outside senders until you confirm each message. A
scheduled payroll-prep run cannot confirm, so it gives the count and leaves those emails
for you.

## Gusto's notice

> These applications and connectors use third-party artificial intelligence models, which may produce inaccurate or incomplete outputs. Gusto is not responsible for errors in responses provided by third-party artificial intelligence models or for any actions taken in your Gusto account based on those responses. You should always verify information and review actions before confirming them. This content is not to be taken as tax, legal, benefits, financial, or HR advice. Since rules and regulations change over time and can vary by location, consult a lawyer, tax, or HR expert for specific guidance. Please see Gusto's Privacy Notice (https://gusto.com/legal/terms/privacy), the Gusto MCP Terms (https://gusto.com/legal/terms/gusto-mcp), and the Gusto AI Assistant Terms (https://gusto.com/legal/terms/ai-assistant).

## Feedback

Questions and corrections: support@kick.co
