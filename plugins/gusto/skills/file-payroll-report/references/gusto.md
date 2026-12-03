# Gusto binding: file-payroll-report

Loaded at Procedure step 2 when Gusto is connected. It reads the client list for the connection check, and it says how the routine finds processed payrolls and gets each payroll journal. File storage has no binding: read its tools at run time.

## Who can connect

- The user is an all-access admin on each client they want included.
- The user has each client's permission to share payroll data with an AI tool.
- Working across more than one client needs Gusto Pro.

Gusto's help article: https://support.gusto.com/article/250715155353740/connect-gusto-to-chatgpt-claude-and-slack

## Check the connections

1. Look at the tools this session has. Gusto is connected when `get_token_info` and `create_reports` are present. File storage is connected when tools for the storage the user named in step 1 are present.
2. Either one missing: name it, tell the user to connect it in their AI tool's connector settings, and stop. Do not interview first.
3. Both present: go on to step 3. Once the user confirms client permission, call `get_token_info` and name the companies in `accessible_resources` to the user.
4. Do not create, move, or change a file to prove a connection works.

## Tools used

| Data need | Tool | Procedure step |
| --- | --- | --- |
| The clients this connection can see | `get_token_info` | 2, 3 |
| Payrolls processed across clients | `get_multi_company_payrolls` | the routine |
| One client's processed payrolls | `list_payrolls` | the routine |
| The payroll journal for one payroll | `create_reports`, then `get_reports` | the routine |
| A client's active employees, for a check the user gives | `list_employees` with `terminated: false` | the routine |

## Call shapes

- `get_token_info`: no parameters. Each company's `uuid` is the `company_uuid` for every other call. Never guess one.
- `get_multi_company_payrolls`: `company_uuids` (the clients in the routine, at most 40), `days_in_future: 0`, and `days_in_past` set to the look-back: 1 for a daily routine, 7 for a weekly one. A processed payroll has `status: "completed"` and a `payroll_uuid`. Each payroll also carries `check_date`, the pay date, seen live on 2026-12-02; the file name takes it from there. A company in `missing_company_uuids` was not loaded: say so, do not report it as having none.
- `list_payrolls`, for one client, only when the Payroll Hub cannot answer, because the call can create unprocessed payroll records for due pay periods. Arguments: `company_uuid`, `processing_statuses: "processed"`, `date_filter_by: "check_date"`, `start_date`, `end_date`. The result is a plain list or an object with `payrolls` and `notes`.
- `list_employees`: `company_uuid`, `terminated: false`. Each employee also carries `ssn` and `date_of_birth`; never copy either into a report, a file name, or a summary.
- `create_reports`: `reports: [{ "report_type": "payroll_journal", "payroll_uuid": "<uuid>" }]`. Do not pass `company_uuid` with `payroll_uuid`. Several payrolls can go in one call, one entry each. An entry with `success: false` has no report to read: list that payroll as skipped with the error.
- `get_reports`: `report_request_uuids` from `create_reports`. `status: "succeeded"` carries `csv_content`. Check at most 5 times. Still not ready: list the payroll as skipped and say the report was still generating.
- The journal is CSV text, not a file and not a PDF. The routine saves that text as a `.csv` file through the file storage connection. If the user asked for a PDF, say Gusto's connection gives CSV and ask before saving.
- `csv_truncated: true` means the report was cut. It is incomplete: do not save it.
- The CSV's `Payroll Totals` row and its employee rows are what the user's checks read. Copy totals from that row. Do not add them up.

## Not available

| Data need | What the skill does without it |
| --- | --- |
| The journal as a PDF | The routine saves the CSV, or lists the payroll and asks. |
| A report queued more than 2 hours ago | Queue it again with `create_reports`. |
| Which payrolls an earlier run filed | The routine reads the folder and skips a file that is already there. |

## Workflow mapping

| Procedure step | Calls |
| --- | --- |
| 2 | The tool list only |
| 3 | `get_token_info` |
| 8 | No call. Check each routine step against the table above |
| The routine, each run | `get_multi_company_payrolls` or `list_payrolls`, `create_reports`, `get_reports`, then the file storage reads and the one add |

The routine never calls `update_payroll` or any other Gusto tool that changes a payroll. In file storage it never uses a tool that deletes, overwrites, moves, or shares a file, or one that creates a folder.

## Without Gusto

The skill stops at step 2 and says Gusto is not connected.

## Tool errors and schema drift

**Tool errors and schema drift:** if a live call is rejected, trust the live error hint over this file. Fix the call and retry once. If the working shape contradicts this file, add a method note to the deliverable so it can be reported and fixed centrally. Never edit this skill file mid-run.

`create_reports` queues a report and changes no payroll, so it needs no confirmation. Adding a file does: on a run by hand, preview the file and its folder, wait for one explicit yes, and save once. A rejected save is not resent as it was. The method note is one line under the routine: `Note: one step worked differently than this skill describes: <what changed>. Please forward this note to whoever sent you the skill.`
