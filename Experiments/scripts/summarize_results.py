#!/usr/bin/env python3
"""Pooled descriptive summary of the project-specific attribute ratings.

Reads the validated aggregate (which keeps questionnaire versions in separate
cohorts) and writes a domain x strategy x item table across all respondents.
The pooled table is descriptive only: v2 and v3 share the same five items and
seven-point scales, while the preference format differs (single vs multi-select).
"""
import argparse
import json
import statistics
from pathlib import Path

DOMAINS = ("speech_rate", "reply_length", "tone", "voice")
DOMAIN_TITLES = {"speech_rate": "Speech rate", "reply_length": "Reply length", "tone": "Tone", "voice": "Voice"}
CONDITIONS = ("E", "A", "N", "S")
IDS = ("A0", "A1", "A2", "A3", "A4")
ITEM_TITLES = {
    "A0": "Requirement fulfillment",
    "A1": "Ease of adjustment",
    "A2": "Perceived control",
    "A3": "Clarification appropriateness",
    "A4": "Overall satisfaction",
}


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def fmt(value):
    return "—" if value is None else f"{value:.2f}"


def vector(values):
    return "[" + ", ".join(f"{v:+d}" for v in values) + "]"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=Path(__file__).resolve().parents[1] / "results")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--json-output", type=Path)
    args = parser.parse_args()
    directory = args.directory
    aggregate = load(directory / "aggregate_results.json")
    participants = [load(p) for p in sorted(directory.glob("participant_[0-9]*.json"))]
    if aggregate["n_unique_participants"] != len(participants):
        raise SystemExit("aggregate_results.json is stale; rerun aggregate_results.py first")
    by_id = {p["participant_id"]: p for p in participants}

    rows = []
    for cohort in aggregate["cohorts"]:
        for row in cohort["ratings"]:
            rows.append({"participant_id": row["participant_id"], **row})

    cells = {}
    for domain in DOMAINS:
        for condition in CONDITIONS:
            for item in IDS:
                values = [r["value"] for r in rows
                          if (r["domain"], r["condition"], r["item_id"]) == (domain, condition, item)
                          and r["status"] == "answered"]
                missing = [r["status"] for r in rows
                           if (r["domain"], r["condition"], r["item_id"]) == (domain, condition, item)
                           and r["status"] != "answered"]
                cells[(domain, condition, item)] = {
                    "n_valid": len(values), "values": values, "missing_by_status": missing,
                    "mean": statistics.mean(values) if values else None,
                    "sample_sd": statistics.stdev(values) if len(values) > 1 else None,
                    "median": statistics.median(values) if values else None,
                    "min": min(values) if values else None, "max": max(values) if values else None,
                }

    preferences = {}
    for domain in DOMAINS:
        votes = {condition: 0 for condition in CONDITIONS}
        votes["no_preference"] = 0
        answered = multi = 0
        per_person = {}
        for pid, participant in by_id.items():
            pref = next(p for p in participant["preferences"] if p["domain"] == domain)
            per_person[pid] = pref
            if pref["status"] == "answered":
                answered += 1
                choices = pref["choices"]
                if len(choices) > 1:
                    multi += 1
                if choices == ["no_preference"]:
                    votes["no_preference"] += 1
                else:
                    for choice in choices:
                        votes[choice] += 1
        preferences[domain] = {"votes": votes, "n_answered": answered, "multi_select": multi}

    differences = []
    for pid, participant in by_id.items():
        for domain in DOMAINS:
            def series(condition):
                return [next(r for r in participant["ratings"]
                             if (r["domain"], r["condition"], r["item_id"]) == (domain, condition, item))["value"]
                        for item in IDS]
            base = series("S")
            differences.append({"participant_id": pid, "domain": domain,
                                "S_minus_N": [a - b for a, b in zip(base, series("N"))],
                                "S_minus_A": [a - b for a, b in zip(base, series("A"))],
                                "S_minus_E": [a - b for a, b in zip(base, series("E"))]})

    lines = [
        "# Project-specific Evaluation — four-respondent descriptive summary",
        "",
        "Generated from `aggregate_results.json` and the four validated participant files. "
        "All cells pool respondents at the item level; no significance test, no total score and no missing-value imputation.",
        "",
        "## Coverage",
        "",
        "| Participant | Questionnaire | Status | Ratings | Speech rate | Reply length | Tone | Voice |",
        "|---|---|---|---:|---|---|---|---|",
    ]
    for pid, participant in by_id.items():
        label = participant["display_label"]
        prefs = []
        for domain in DOMAINS:
            pref = next(p for p in participant["preferences"] if p["domain"] == domain)
            prefs.append("+".join(pref["choices"]) if pref["status"] == "answered" else pref["status"])
        lines.append(
            f"| {pid} ({label}) | {participant['source']['questionnaire_version'].split('-')[-1]} | "
            f"{participant['completion_status']} | {sum(r['status'] == 'answered' for r in participant['ratings'])} | "
            + " | ".join(prefs) + " |"
        )
    lines += [
        "",
        "P001 was collected with `attribute-summary-feedback-v2`; P002–P004 used `attribute-summary-feedback-v3`. "
        "The aggregate keeps the two versions in separate cohorts. The item pool below is valid because both versions "
        "use the same five items and 1–7 scales; the versions differ in preference format, so pooled preference counts "
        "are reported alongside the per-person sets.",
        "",
        "## Item means across four respondents",
        "",
        "Cell format: mean (sample SD); all n = 4 and no item was missing or marked unable to judge.",
        "",
        "| Domain | Item | E | A | N | S |",
        "|---|---|---|---|---|---|",
    ]
    for domain in DOMAINS:
        for item in IDS:
            values = []
            for condition in CONDITIONS:
                cell = cells[(domain, condition, item)]
                values.append(f"{fmt(cell['mean'])} ({fmt(cell['sample_sd'])})")
            lines.append(f"| {DOMAIN_TITLES[domain]} | {item} {ITEM_TITLES[item]} | " + " | ".join(values) + " |")

    lines += [
        "",
        "## Within-person differences by domain",
        "",
        "Vectors follow A0, A1, A2, A3, A4. Positive values mean the respondent rated S higher than the comparison strategy.",
        "",
        "| Participant | Domain | S−N | S−A | S−E |",
        "|---|---|---|---|---|",
    ]
    for row in differences:
        lines.append(
            f"| {row['participant_id']} | {DOMAIN_TITLES[row['domain']]} | {vector(row['S_minus_N'])} | "
            f"{vector(row['S_minus_A'])} | {vector(row['S_minus_E'])} |"
        )

    lines += [
        "",
        "## Strategy preferences",
        "",
        "Each selected strategy counts once; multi-select sets are retained and percentages can sum above 100%.",
        "",
        "| Domain | Answered | E | A | N | S | No preference | Multi-select respondents |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for domain in DOMAINS:
        pref = preferences[domain]
        votes = pref["votes"]
        lines.append(
            f"| {DOMAIN_TITLES[domain]} | {pref['n_answered']} | {votes['E']} | {votes['A']} | "
            f"{votes['N']} | {votes['S']} | {votes['no_preference']} | {pref['multi_select']} |"
        )

    lines += [
        "",
        "## Reading notes",
        "",
        "- The five items are reported separately; they are not averaged into a standardized total. A1 adapts SEQ-style ease content and A2 adapts SASSI control content, both scoped to a domain-level retrospective judgment.",
        "- Module ratings are not expanded into task-level observations. Four respondents do not provide 32 or 128 independent samples.",
        "- The pooled table is descriptive. It does not test strategy superiority, equivalence, or a version effect; the small sample and the shared frozen materials do not support those claims.",
        "- SUS is a separate assessment of the integrated Selective system and is not derived from these ratings.",
        "",
        "Reproduce with `python Experiments/scripts/summarize_results.py` after `python Experiments/scripts/aggregate_results.py`.",
    ]

    output = args.output or directory / "summary.md"
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    payload = {
        "schema": "project-specific-summary-v1",
        "n_participants": len(participants),
        "versions": {v: sum(p["source"]["questionnaire_version"] == v for p in participants)
                     for v in sorted({p["source"]["questionnaire_version"] for p in participants})},
        "items": [{"domain": d, "item_id": i, "conditions": {
            c: {k: cells[(d, c, i)][k] for k in ("n_valid", "mean", "sample_sd", "median", "min", "max", "missing_by_status")}
            for c in CONDITIONS}} for d in DOMAINS for i in IDS],
        "differences": differences,
        "preferences": {d: preferences[d] for d in DOMAINS},
    }
    json_output = args.json_output or directory / "summary.json"
    json_output.write_text(json.dumps(payload, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(f"{len(participants)} participants; wrote {output.name} and {json_output.name}")


if __name__ == "__main__":
    main()
