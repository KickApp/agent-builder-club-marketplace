# Gusto binding: find-a-routine

Loaded at Procedure step 1 when Gusto is connected. It reads the client list for the connection check, and it says how to judge what the connector can do in step 5.

## Who can connect

- The user is an all-access admin on each client they want included.
- The user has each client's permission to share payroll data with an AI tool.
- Working across more than one client needs Gusto Pro.

Gusto's help article: https://support.gusto.com/article/250715155353740/connect-gusto-to-chatgpt-claude-and-slack

## Check the connection

1. Look at the tools this session has. Gusto is connected when `get_token_info` and `list_payrolls` are present.
2. Missing: say so, tell the user to connect Gusto in their AI tool's connector settings, and stop. Do not interview first.
3. Present: go on to step 2. Once the user confirms client permission, call `get_token_info` and name the companies in `accessible_resources` to the user.
4. Do not change anything to prove the connection works.

## Tools used

| Data need | Tool | Procedure step |
| --- | --- | --- |
| The clients this connection can see | `get_token_info` | 1, 2 |
| What the connector can do | The live tool list and each tool's description | 5 |

## Call shapes

- `get_token_info`: no parameters. Each company's `uuid` is the `company_uuid` for every other call. Never guess one.

## What the connector can do

In step 5, read the live tool list. A task is something the connector can do only when a tool in that list does it. If no tool fits, or the description leaves it unclear, say you are not sure. Do not guess a tool name, a parameter, or a capability. What was seen on 2026-11-29:

| Task | Tool | Note |
| --- | --- | --- |
| Which clients have payroll due, and by when | `get_multi_company_payrolls` | Returns each payroll's `run_payroll_by` date, `status`, and in-app `blockers` codes. An empty `blockers` list does not mean the payroll can run |
| What blocks a payroll | `list_payroll_blockers` | Needs a payroll UUID. A payroll not yet calculated has none in the Payroll Hub, and getting one from `list_payrolls` creates a draft, so a routine across clients reports the Hub codes and says they may be incomplete |
| One client's payrolls and their detail | `list_payrolls`, `get_payroll` | A payroll not yet calculated shows no roster |
| A payroll journal, cash requirements, or contractor payments report | `create_reports`, `get_reports` | Returns CSV text, not a file |
| Employees, pay rates, pay schedules | `list_employees`, `get_pay_schedules` | |
| Hours tracked in Gusto | `list_time_records` | Empty when the client has no time tracking |
| Time off balances and requests | `get_time_off_balances`, `get_time_off_requests` | Schema only. Not called live |
| Enter hours or a bonus on an unprocessed payroll | `update_payroll` | A write. Values replace, they do not add |
| A raise | `update_compensation` | A write |
| Add an employee or contractor | `manage_company_members` | A write |

## Not available

| Data need | What the skill does without it |
| --- | --- |
| Running or submitting a payroll | No tool does it. Say the user does that in Gusto. |
| Sending a client a message or email | No Gusto tool does it. Name the connection the user would need. |
| Saving a file | No Gusto tool does it. Name the file storage connection. |
| Reading email, texts, or spreadsheets | No Gusto tool does it. Name the connection. |

For "what I would need to connect", look at the other tools this session has. A task that reads email, files, or a calendar needs that connection, and the assessment names it.

## Workflow mapping

| Procedure step | Calls |
| --- | --- |
| 1 | The tool list only |
| 2 | `get_token_info` |
| 5 | No call. Read the tool list and the table above |
| 6 | No call. A routine names no tool |

## Without Gusto

The skill stops at step 1 and says Gusto is not connected.

## Tool errors and schema drift

**Tool errors and schema drift:** if a live call is rejected, trust the live error hint over this file. Fix the call and retry once. If the working shape contradicts this file, add a method note to the deliverable so it can be reported and fixed centrally. Never edit this skill file mid-run.

This skill makes no writes. A Gusto tool that sends, drafts, creates, or updates anything is never called. A routine it writes shows any change first and waits for the user's yes, per the Gusto safety profile. The method note is one line under the assessment: `Note: one step worked differently than this skill describes: <what changed>. Please forward this note to whoever sent you the skill.`
