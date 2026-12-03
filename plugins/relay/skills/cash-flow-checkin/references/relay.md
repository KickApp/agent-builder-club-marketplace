# Relay

Read only. Published tools: https://mcp.docs.relayfi.com/. Every call needs `intent` (1 to 500 characters) saying what the user asked and why this call serves it. The wording is yours. One sentence reused across calls is enough. Do not call `list_invoices`, `get_invoice`, `list_contacts`, `get_contact`, `list_catalog_items`, `get_catalog_item`, `list_tax_rates`, `list_discounts`, or the card tools. This check-in does not use them. Do not call `list_bank_statements` or `download_bank_statement`.

## Tool errors and schema drift

**Tool errors and schema drift:** if a live call is rejected, trust the live error hint (and any loaded guide) over this skill's examples. Fix the call and retry once. For writes, a rejected call restarts the confirmation flow: re-preview, never resend a stale confirmation token. If the working shape contradicts this skill's text, add a method note to the deliverable so it can be reported and fixed centrally.

A missing-scope error is the hint. Retry that same call once. If it fails again, do not switch to another tool.

## Which step

| Procedure step | Call |
| --- | --- |
| 2 | `list_organizations`, then `list_accounts` |
| 3 | `list_transactions` |

## Calls

`list_organizations`

- `intent` only. This call takes no `organizationId`.
- Use `id` as `organizationId` after this. `name` is display only.
- One organization in `data`: continue. More than one: ask.

`list_accounts`

- `organizationId`, `intent`, `pageSize` 100
- Follow `pagination.nextCursor` only when `pagination.hasNextPage` is true. Send the same `pageSize`. Do not edit a cursor.
- The account `name` is the display name. Copy `id` and `name` for each account into the script input.
- Last four: `accountNumberLast4`. Balances are not targets. Do not compare a balance with the notes.

`list_transactions`

- `organizationId`, `accountId`, `intent`
- `occurredAfter` and `occurredBefore`: baseline start through the quarter end, `YYYY-MM-DD`. Not `since` or `until`.
- `pageSize` 100. Follow `nextCursor` only when `hasNextPage` is true, with the same filters.
- Money on a line is unsigned. `direction` is `credit` or `debit`. Pass both through.
- Copy `status`, `type`, and `counterpartyName` (as `counterparty`). Copy `occurredAt` into `date` whole, including a time. Do not trim it.
- Copy `transferAccountId` and the description as returned, and keep every other field on the line. A transfer between the client's accounts can come back with `counterpartyName` null; the other account is in `transferAccountId` and in the description ("To Operating", "From Profit"). The script maps `transferAccountId` to the account name. Do not look it up by hand.
- `status` values include `settled`, `pending`, `created`, `processing`, `returned`, `canceled`, `unknown`.

`get_account` and `get_transaction` are optional reads when a list row is missing a field you must copy. Same `organizationId` and `intent`, plus the id.
