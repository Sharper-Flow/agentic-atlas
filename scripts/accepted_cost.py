#!/usr/bin/env python3
"""Calculate cost per accepted outcome from a JSON ledger."""

import argparse
import json
import sys
from decimal import Context, Decimal, DecimalException, Inexact, InvalidOperation, localcontext

# Totals must be exact; only the final ratio may round.
PRECISION = 28
EXACT = Context(prec=PRECISION, traps=[InvalidOperation, Inexact])
RATIO = Context(prec=PRECISION)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result


def fields(value, expected, label):
    if not isinstance(value, dict) or set(value) != set(expected):
        raise ValueError(f"{label} must have exactly: {', '.join(expected)}")


def number(value, label):
    if not isinstance(value, Decimal) or not value.is_finite() or value < 0:
        raise ValueError(f"{label} must be a finite non-negative number")
    return value.copy_abs()


def plain(value):
    return format(value, "f")


def name(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be a non-empty string")
    return value


def calculate(ledger):
    with localcontext(EXACT):
        return totals(ledger)


def totals(ledger):
    fields(ledger, ("human_cost_per_minute", "workflows"), "ledger")
    rate = number(ledger["human_cost_per_minute"], "human_cost_per_minute")
    workflows = ledger["workflows"]
    if not isinstance(workflows, list) or not workflows:
        raise ValueError("workflows must be a non-empty array")
    result, names = [], set()
    for workflow in workflows:
        fields(workflow, ("name", "outcomes"), "workflow")
        workflow_name = name(workflow["name"], "workflow name")
        if workflow_name in names:
            raise ValueError(f"duplicate workflow: {workflow_name}")
        names.add(workflow_name)
        outcomes = workflow["outcomes"]
        if not isinstance(outcomes, list) or not outcomes:
            raise ValueError("outcomes must be a non-empty array")
        ids, minutes, machine = set(), Decimal(0), Decimal(0)
        accepted = attempts = 0
        unknown = False
        for outcome in outcomes:
            fields(outcome, ("id", "accepted", "attempts"), "outcome")
            outcome_id = name(outcome["id"], "outcome id")
            if outcome_id in ids:
                raise ValueError(f"duplicate outcome id in {workflow_name}: {outcome_id}")
            ids.add(outcome_id)
            status = outcome["accepted"]
            if status is not True and status is not False and status is not None:
                raise ValueError("accepted must be true, false, or null")
            accepted += status is True
            unknown |= status is None
            entries = outcome["attempts"]
            if not isinstance(entries, list) or not entries:
                raise ValueError("attempts must be a non-empty array")
            for entry in entries:
                fields(entry, ("human_minutes", "machine_cost"), "attempt")
                minutes += number(entry["human_minutes"], "human_minutes")
                machine += number(entry["machine_cost"], "machine_cost")
                attempts += 1
        labor = minutes * rate
        total = labor + machine
        ratio = RATIO.divide(total, accepted) if accepted and not unknown else None
        result.append({
            "workflow": workflow_name, "attempts": attempts,
            "outcomes": len(outcomes), "known_accepted": accepted,
            "acceptance": "unknown" if unknown else "known",
            "human_minutes": plain(minutes), "human_cost": plain(labor),
            "machine_cost": plain(machine), "total_cost": plain(total),
            "cost_per_accepted": None if ratio is None else plain(ratio),
        })
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", help="path to JSON ledger")
    args = parser.parse_args()
    try:
        with open(args.ledger, encoding="utf-8") as source:
            ledger = json.load(source, parse_float=Decimal, parse_int=Decimal,
                               object_pairs_hook=unique_object)
        print(json.dumps(calculate(ledger), indent=2))
    except DecimalException:
        print(f"error: totals must be exact within {PRECISION} significant digits",
              file=sys.stderr)
        return 1
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
