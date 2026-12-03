# Gusto binding: payroll-prep

Loaded at Procedure step 1 when Gusto is connected. It reads the client list for the connection check, and it says what the routine may read and write. Email has no binding: read its tools at run time.

## Who can connect

- The user is an all-access admin on each client they want included.
- The user has each client's permission to share payroll data with an AI tool.
- Working across more than one client needs Gusto Pro.

Gusto's help article: https://support.gusto.com/article/250715155353740/connect-gusto-to-chatgpt-claude-and-slack

## Check the connections

1. Look at the tools this session has. Gusto is connected when `get_token_info` and `list_payrolls` are present. Email is connected when tools that read the user's mailbox are present.
2. Either one missing: name it, tell the user to connect it in their AI tool's connector settings, and stop. Do not interview first.
3. Both present: go on to step 2. Once the user confirms client permission, call `get_token_info` and name the companies in `accessible_resources` to the user.
4. Do not send, draft, or change anything to prove a connection works.

## Tools used

| Data need | Tool | Procedure step |
| --- | --- | --- |
| The clients this connection can see | `get_token_info` | 1, 2 |
| What is due across the clients who emailed | `get_multi_company_payrolls` | the routine |
| One client's unprocessed payroll | `list_payrolls`, then `get_payroll` | the routine |
| What blocks a payroll | `list_payroll_blockers` | the routine |
| Who is hourly and who is salaried | `list_employees` | the routine |
| Pay frequency and pay days | `get_pay_schedules` | the routine |
| Hours already tracked in Gusto | `list_time_records` | the routine |
| Prep hours or a bonus | `update_payroll` | the routine |

## Call shapes

- `get_token_info`: no parameters. Each company's `uuid` is the `company_uuid` for every other call. Never guess one.
- `get_multi_company_payrolls`: `company_uuids` (only the clients who emailed, at most 40), `days_in_past: 7`, `days_in_future: 35`. Call it first, once, for every client who emailed. A payroll not yet calculated has `payroll_uuid: null` here.
- `list_payrolls`: `company_uuid`, `processing_statuses: "unprocessed"`. Pick the payroll whose `pay_period` matches the email. The result is a plain list or an object with `payrolls` and `notes`. This call creates the unprocessed payroll record for a due pay period that has none. Call it only for a client whose email holds a change the routine may prep, and only when the Payroll Hub gives no `payroll_uuid` for that pay period. An email that is only listed needs no payroll lookup.
- `get_payroll`: `payroll_uuid`, `company_uuid`. When `unavailable_data` includes `employee_compensations`, the payroll is not calculated and the roster is hidden. It is not empty.
- `list_payroll_blockers`: `payroll_uuid`, `company_uuid`. Returns a list of `key` and `message`. Call it before any `update_payroll` on that payroll. An empty `blockers` list in the Payroll Hub is not this check. Any blocker returned: do not call `update_payroll` on that payroll, and list each `message` with the change.
- `list_employees`: `company_uuid`. `jobs[].compensations[].flsa_status` says whether hours can be edited. The response carries `ssn` and `date_of_birth`. Never copy either into the summary.
- `update_payroll`: `payroll_uuid`, `company_uuid`, and `employee_compensations` with only the employees that change. Values replace: for "add 5 hours" to 40, send `"45"` and show "40 to 45". Hours go in `hourly_compensations` with `name`, `hours`, and `job_uuid`, and only for Nonexempt, Salaried Nonexempt, or Commission Only Nonexempt employees. A bonus goes in `fixed_compensations` with a `name` Gusto already lists. Amounts and hours are strings. An employee in `not_applied` was not changed: say so.
- An uncalculated payroll shows its roster only through `update_payroll` with an empty `employee_compensations` array. On a run by hand, tell the user and wait for a yes before that call. On a scheduled run, list the change instead.

## Not available

| Data need | What the skill does without it |
| --- | --- |
| Running or submitting a payroll | No tool does it, and the Rules forbid it. The user submits in Gusto. |
| Creating an off-cycle or bonus payroll | No tool does it. The routine lists the change. |
| Editing deductions | `update_payroll` cannot. The routine lists the change. |
| Marking an email as handled | The routine lists every email it read. |

Raises go through `update_compensation` and new hires through `manage_company_members`. Neither is called on a scheduled run. Each is called only when the user asks in chat for that one change, after reading its live schema, a preview, and the user's yes. Terminations have no tool here: leave them to the user in Gusto.

## Workflow mapping

| Procedure step | Calls |
| --- | --- |
| 1 | The tool list only |
| 2 | `get_token_info` |
| 10 | No call. Check each routine step against the table above |
| The routine, each run | Mailbox reads, then `get_multi_company_payrolls`. For a client with a change to prep: `list_payrolls` only when the Hub gives no `payroll_uuid`, then `get_payroll`, `list_payroll_blockers`, `list_employees`, and `update_payroll` only when no blocker came back |

## Without Gusto

The skill stops at step 1 and says Gusto is not connected.

## Tool errors and schema drift

**Tool errors and schema drift:** if a live call is rejected, trust the live error hint over this file. Fix the call and retry once. If the working shape contradicts this file, add a method note to the deliverable so it can be reported and fixed centrally. Never edit this skill file mid-run.

A write follows the Gusto safety profile: read the current values, preview the change, wait for one explicit yes, apply once. A rejected write is not resent as it was: preview it again and wait for the user. The method note is one line under the routine: `Note: one step worked differently than this skill describes: <what changed>. Please forward this note to whoever sent you the skill.`
