#!/usr/bin/env python3
"""Compare a quarter's allocations with the client notes.

The model passes figures through and prints this report unchanged.
This script is the only place that divides or subtracts.

Interim defaults, until the firm sets its own:
- an allocation counts when it leaves Income within 3 days after the deposit
- a rate drop is a later deposit more than 5 points under the tax target
- the purchase question looks at the 14 days before that first short deposit
- the purchase is the largest debit there that is not payroll
- a transfer names its other account by counterparty, by that account's ID on the line
  (Relay: transferAccountId), or as "To <account>" or "From <account>" in its text
"""

import json
import re
import sys
from datetime import datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP

WINDOW_DAYS = 3
DROP_POINTS = Decimal("5")
LOOKBACK_DAYS = 14


def money(value):
    if isinstance(value, dict):
        if "cents" in value and value.get("cents") is not None:
            return (Decimal(str(value["cents"])) / Decimal(100)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        value = value.get("amount", value.get("display", value.get("value")))
    text = str(value).replace(",", "").replace("$", "").strip()
    return Decimal(text).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def dollars(value):
    amount = money(value)
    if amount == amount.to_integral_value():
        return f"${amount:,.0f}"
    return f"${amount:,.2f}"


def spoken_date(value):
    return f"{value.strftime('%b')} {value.day}"


def parse_date(value):
    return datetime.strptime(str(value)[:10], "%Y-%m-%d").date()


def signed(line):
    amount = money(line["amount"])
    direction = str(line.get("direction", "")).lower()
    if direction == "credit":
        return amount
    if direction == "debit":
        return -amount
    raise ValueError(f"line {line.get('id')} has no credit or debit direction")


def percent(part, whole):
    if whole == 0:
        return Decimal("0.0")
    return (part / whole * Decimal(100)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


def other_account(raw, own, names, ids):
    counterparty = str(raw.get("counterparty") or "").strip()
    if counterparty in names:
        return counterparty
    if counterparty and "transfer" not in str(raw.get("type", "")).lower():
        return None
    texts = list(strings({key: value for key, value in raw.items() if key != "counterparty"}))
    for text in texts:
        name = ids.get(text.strip())
        if name and name != own:
            return name
    for name in sorted(names, key=len, reverse=True):
        if name == own:
            continue
        pattern = re.compile(rf"\b(?:to|from)\s+{re.escape(name)}\b", re.IGNORECASE)
        if any(pattern.search(text) for text in texts):
            return name
    return None


def is_transfer(line, names):
    return line["_other"] is not None and line["_other"] in names


def find_tax_account(payload, targets):
    named = payload.get("tax_account")
    if named:
        if named not in targets:
            raise ValueError(f"tax_account {named!r} is not in targets")
        return named
    matches = [name for name in targets if re.search(r"\btax\b", name, re.IGNORECASE)]
    return matches[0] if len(matches) == 1 else None


def payer(line):
    return str(line.get("counterparty") or "").strip() or "Unnamed payer"


def is_payroll(line):
    text = " ".join(strings({key: line.get(key) for key in ("counterparty", "description", "memo", "type")}))
    return "payroll" in text.lower()


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: checkin.py <input.json>")
    payload = json.loads(open(sys.argv[1], encoding="utf-8").read())
    sys.stdout.write(render(payload))


def render(payload):
    period_start = parse_date(payload["period_start"])
    period_end = parse_date(payload["period_end"])
    income_name = payload["income_account"]
    operating_name = payload["operating_account"]
    targets = {name: Decimal(str(value)) for name, value in payload["targets"].items()}
    names = {account["name"] for account in payload["accounts"]}
    names.add(income_name)
    ids = {str(account["id"]): account["name"] for account in payload["accounts"] if account.get("id")}

    lines = []
    for account in payload["accounts"]:
        for raw in account.get("lines") or []:
            status = str(raw.get("status", "settled")).lower()
            if status in {"canceled", "cancelled", "returned"}:
                continue
            lines.append({
                **raw,
                "_account": account["name"],
                "_date": parse_date(raw["date"]),
                "_signed": signed(raw),
                "_other": other_account(raw, account["name"], names, ids),
            })

    seen = {
        str(line.get("counterparty"))
        for line in lines
        if line["_date"] < period_start and line.get("counterparty")
    }
    in_period = [line for line in lines if period_start <= line["_date"] <= period_end]

    deposits = [
        line for line in in_period
        if line["_account"] == income_name and line["_signed"] > 0 and not is_transfer(line, names)
    ]
    deposits.sort(key=lambda line: (line["_date"], str(line.get("counterparty"))))

    allocs = [
        line for line in in_period
        if line["_account"] == income_name and line["_signed"] < 0
        and is_transfer(line, targets)
    ]
    used = set()

    def take_alloc(deposit, account):
        choices = [
            line for line in allocs
            if id(line) not in used
            and line["_other"] == account
            and deposit["_date"] <= line["_date"] <= deposit["_date"] + timedelta(days=WINDOW_DAYS)
        ]
        if not choices:
            return Decimal("0.00")
        choices.sort(key=lambda line: (line["_date"], abs(line["_signed"])))
        chosen = choices[0]
        used.add(id(chosen))
        return abs(chosen["_signed"])

    deposit_rows = []
    for deposit in deposits:
        split = {account: take_alloc(deposit, account) for account in targets}
        deposit_rows.append((deposit, split))

    income_total = sum((row[0]["_signed"] for row in deposit_rows), Decimal("0.00"))
    actual = {account: sum((split[account] for _, split in deposit_rows), Decimal("0.00")) for account in targets}

    tax_name = find_tax_account(payload, targets)
    early_rows = []
    later_rows = []
    if tax_name and deposit_rows:
        target_tax = targets[tax_name]
        short_rows = []
        full_rows = []
        for deposit, split in deposit_rows:
            rate = percent(split[tax_name], deposit["_signed"])
            if rate < target_tax - DROP_POINTS:
                short_rows.append((deposit, split))
            else:
                full_rows.append((deposit, split))
        if short_rows and full_rows and full_rows[0][0]["_date"] < short_rows[0][0]["_date"]:
            first_short = short_rows[0][0]["_date"]
            early_rows = [(deposit, split) for deposit, split in deposit_rows if deposit["_date"] < first_short]
            later_rows = [(deposit, split) for deposit, split in deposit_rows if deposit["_date"] >= first_short]

    purchase = None
    if later_rows and tax_name:
        first_short = later_rows[0][0]["_date"]
        window_start = first_short - timedelta(days=LOOKBACK_DAYS)
        candidates = [
            line for line in in_period
            if line["_account"] == operating_name and line["_signed"] < 0 and not is_transfer(line, names)
            and window_start <= line["_date"] < first_short
            and line.get("counterparty") and not is_payroll(line)
        ]
        if candidates:
            purchase = min(candidates, key=lambda line: line["_signed"])

    misdirected = [
        line for line in in_period
        if line["_account"] != income_name and line["_signed"] > 0 and not is_transfer(line, names)
    ]
    misdirected.sort(key=lambda line: (line["_date"], str(line.get("counterparty"))))

    newcomers = [
        deposit for deposit, _ in deposit_rows
        if deposit.get("counterparty") and str(deposit.get("counterparty")) not in seen
    ]

    covers = [
        line for line in in_period
        if line["_account"] != income_name and line["_account"] != operating_name
        and line["_signed"] < 0 and is_transfer(line, {operating_name})
    ]
    covers.sort(key=lambda line: (line["_date"], line["_account"]))

    gaps = {}
    for account, target in targets.items():
        expected = (income_total * target / Decimal(100)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        gaps[account] = expected - actual[account]
    paired = {}
    used_over = set()
    for short_name, short_gap in gaps.items():
        if short_gap <= Decimal("0.50"):
            continue
        for over_name, over_gap in gaps.items():
            if over_name in used_over or over_gap >= Decimal("-0.50"):
                continue
            if abs(short_gap - abs(over_gap)) <= Decimal("0.50"):
                paired[short_name] = over_name
                used_over.add(over_name)
                break

    out = [
        "Quarterly cash flow check-in",
        f"Client: {payload.get('client')}",
        f"Period: {spoken_date(period_start)} to {spoken_date(period_end)}, {period_end.year}",
        "",
        "Allocation summary",
        f"Income deposits in the quarter: {dollars(income_total)}",
    ]
    for account, target in targets.items():
        got = actual[account]
        rate = percent(got, income_total)
        gap = gaps[account]
        if account in paired:
            tail = f"Short {dollars(gap)}, the same amount {paired[account]} is over."
        elif account in used_over:
            short_name = next(name for name, over in paired.items() if over == account)
            tail = f"Over {dollars(gaps[short_name])}, the same amount {short_name} is short."
        elif gap > Decimal("0.50"):
            tail = f"Short {dollars(gap)}."
        elif gap < Decimal("-0.50"):
            tail = f"Over {dollars(abs(gap))}."
        else:
            tail = "In line with the notes."
        out.append(f"{account}: {dollars(got)}, {rate}% of deposits. Notes {target}%. {tail}")

    flags = []
    questions = []
    agenda = []

    if tax_name and income_total:
        got = actual[tax_name]
        rate = percent(got, income_total)
        expected = (income_total * targets[tax_name] / Decimal(100)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        if expected - got > Decimal("0.50") or later_rows:
            text = (
                f"{tax_name} averaged {rate}% of income deposits against {targets[tax_name]}% in the notes. "
                f"Actual {dollars(got)}, notes {dollars(expected)}. "
                "The tax set-aside is not keeping up."
            )
            if tax_name in paired:
                text += f" The extra in {paired[tax_name]} is the same money, so this is one finding."
            if later_rows:
                early_total = sum((row[0]["_signed"] for row in early_rows), Decimal("0.00"))
                later_total = sum((row[0]["_signed"] for row in later_rows), Decimal("0.00"))
                early_tax = sum((row[1][tax_name] for row in early_rows), Decimal("0.00"))
                later_tax = sum((row[1][tax_name] for row in later_rows), Decimal("0.00"))
                text += (
                    f" Deposits through {spoken_date(early_rows[-1][0]['_date'])} allocated "
                    f"{percent(early_tax, early_total)}% to {tax_name}. From {spoken_date(later_rows[0][0]['_date'])} "
                    f"they allocated {percent(later_tax, later_total)}%."
                )
            if purchase is not None:
                text += (
                    f" On {spoken_date(purchase['_date'])} {payer(purchase)}, "
                    f"{dollars(abs(purchase['_signed']))}, left {operating_name} just before the drop."
                )
            if purchase is not None:
                text += " Ask: was the drop to help cover that purchase?"
                questions.append(
                    f"The {tax_name} set-aside dropped after the {dollars(abs(purchase['_signed']))} "
                    f"{payer(purchase)} purchase on {spoken_date(purchase['_date'])}. "
                    "Was the drop to help cover it?"
                )
                agenda.append(
                    f"{tax_name} came in short of the notes, the rate dropped, and whether the drop covered the {payer(purchase)} purchase."
                )
            elif later_rows:
                text += " Ask: what changed?"
                questions.append(
                    f"The {tax_name} set-aside dropped starting {spoken_date(later_rows[0][0]['_date'])}. What changed?"
                )
                agenda.append(f"{tax_name} came in short of the notes, and the allocation rate dropped during the quarter.")
            else:
                text += " Ask: what changed?"
                questions.append(f"Less went to {tax_name} this quarter than we planned. Did something change?")
                agenda.append(f"{tax_name} came in short of the notes.")
            flags.append(text)

    for line in misdirected:
        flags.append(
            f"{spoken_date(line['_date'])} {payer(line)}, {dollars(line['_signed'])}, "
            f"landed in {line['_account']} rather than {income_name}, so it was not allocated. "
            "It never split, so the other accounts missed their share. "
            f"Ask: should that deposit have run through {income_name}?"
        )
        questions.append(
            f"{payer(line)} paid {dollars(line['_signed'])} into {line['_account']} on "
            f"{spoken_date(line['_date'])} instead of {income_name}. Should that have gone through {income_name}?"
        )
        agenda.append(f"{payer(line)} landed in {line['_account']} instead of {income_name}.")

    for line in newcomers:
        flags.append(
            f"{spoken_date(line['_date'])} {payer(line)}, {dollars(line['_signed'])}, "
            "is a payer with no activity before the quarter. "
            "We don't know what the money was for, and a new payer may need a W-9. "
            "Ask: what was it for, and was a W-9 collected?"
        )
        questions.append(
            f"{payer(line)} paid {dollars(line['_signed'])} on {spoken_date(line['_date'])}, "
            "and they're new to us. What was it for, and did you collect a W-9?"
        )
        agenda.append(f"What the {payer(line)} deposit was for, and whether a W-9 was collected.")

    for line in covers:
        flags.append(
            f"{spoken_date(line['_date'])} {dollars(abs(line['_signed']))} moved from {line['_account']} to {operating_name}. "
            "That set-aside was used for spending, so it is not building. "
            "Ask: what was that transfer for?"
        )
        questions.append(
            f"On {spoken_date(line['_date'])}, {dollars(abs(line['_signed']))} moved from {line['_account']} to {operating_name}. "
            "What was that for?"
        )
        agenda.append(f"What the transfer from {line['_account']} to {operating_name} was for.")

    out.append("")
    out.append("Flags")
    if flags:
        for number, text in enumerate(flags, start=1):
            out.append(f"{number}. {text}")
    else:
        out.append("None.")

    out.append("")
    out.append("Agenda")
    if agenda:
        for number, text in enumerate(agenda[:4], start=1):
            out.append(f"{number}. {text}")
    else:
        out.append("Nothing to discuss.")

    out.append("")
    out.append("Note to the client")
    if questions:
        contact = str(payload.get("contact") or "").strip()
        greeting = f"Hi {contact}," if contact else "Hi,"
        span = f"{period_start.strftime('%B')} through {period_end.strftime('%B')}"
        out.append(greeting)
        out.append("")
        bullets = questions[:2] + ([" ".join(questions[2:])] if questions[2:] else [])
        opener = "One thing" if len(bullets) == 1 else "A few things"
        out.append(f"{opener} from {span} I'd like your read on before we talk.")
        out.append("")
        for bullet in bullets:
            out.append(f"- {bullet}")
        out.append("")
        out.append("Thanks,")
    else:
        out.append("Nothing to ask.")
    out.append("")
    out.append("Posted: nothing.")
    return "\n".join(out).rstrip() + "\n"


if __name__ == "__main__":
    main()
