#!/usr/bin/env python3
"""Validate explicit SUS files and write a fresh, auditable descriptive report.

This program checks recorded provenance, not whether an experience actually happened.
Only participants can supply the subjective responses. No imputation is performed.
"""

import argparse
from collections import defaultdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import statistics
import sys

ITEMS = tuple(f"SUS{i:02d}" for i in range(1, 11))
SCHEMA_PATH = Path(__file__).with_name("schema.json")
SCHEMA = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
VERSIONS = {
    "schema_version": "sus-system-feedback-v1",
    "assessment_type": "standardized_usability",
    "evaluation_target": "vr_tutor_selective",
    "protocol_version": "sus-selective-vr-protocol-v1",
    "questionnaire_version": "sus-original-en-10-v1",
    "instruction_version": "sus-selective-vr-instruction-v1",
    "score_version": "brooke-original-v1",
}


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def timestamp(value):
    if not nonempty(value):
        raise ValueError("missing timezone-qualified ISO 8601 timestamp")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError("timestamp must include timezone")
    return parsed


def schema_errors(value, rule, path="record"):
    """Validate the JSON Schema keywords used by this package, without dependencies."""
    errors = []
    types = rule.get("type", [])
    types = [types] if isinstance(types, str) else types
    actual = ("null" if value is None else "boolean" if type(value) is bool else
              "integer" if type(value) is int else "number" if type(value) is float else
              "string" if isinstance(value, str) else "array" if isinstance(value, list) else "object")
    if types and actual not in types and not (actual == "integer" and "number" in types):
        return [f"{path}: expected type {types}, found {actual}"]
    if "const" in rule and (type(value) is not type(rule["const"]) or value != rule["const"]):
        errors.append(f"{path}: expected {rule['const']!r}")
    if "enum" in rule and value not in rule["enum"]:
        errors.append(f"{path}: not an allowed value")
    if isinstance(value, dict):
        for key in rule.get("required", []):
            if key not in value:
                errors.append(f"{path}.{key}: required field missing")
        properties = rule.get("properties", {})
        if rule.get("additionalProperties") is False:
            errors.extend(f"{path}.{key}: unrecognized field" for key in value if key not in properties)
        for key in value.keys() & properties.keys():
            errors.extend(schema_errors(value[key], properties[key], f"{path}.{key}"))
    if isinstance(value, str) and len(value) < rule.get("minLength", 0):
        errors.append(f"{path}: string too short")
    if isinstance(value, list):
        if len(value) < rule.get("minItems", 0):
            errors.append(f"{path}: list too short")
        if "items" in rule:
            for i, item in enumerate(value):
                errors.extend(schema_errors(item, rule["items"], f"{path}[{i}]"))
    if type(value) in (int, float):
        if "minimum" in rule and value < rule["minimum"]:
            errors.append(f"{path}: below minimum")
        if "maximum" in rule and value > rule["maximum"]:
            errors.append(f"{path}: above maximum")
        if "exclusiveMinimum" in rule and value <= rule["exclusiveMinimum"]:
            errors.append(f"{path}: must exceed minimum")
    if value is not None and rule.get("format") == "date-time":
        try:
            timestamp(value)
        except (ValueError, TypeError):
            errors.append(f"{path}: timezone-qualified ISO timestamp required")
    for subrule in rule.get("allOf", []):
        errors.extend(schema_errors(value, subrule, path))
    if "if" in rule and not schema_errors(value, rule["if"], path):
        errors.extend(schema_errors(value, rule.get("then", {}), path))
    return errors


def answer_errors(answers):
    if not isinstance(answers, dict):
        return ["answers must be an object containing SUS01 through SUS10"]
    errors = []
    if set(answers) != set(ITEMS):
        errors.append("answers must contain exactly SUS01 through SUS10")
    for item in ITEMS:
        value = answers.get(item)
        if type(value) is not int or not 1 <= value <= 5:
            errors.append(f"{item}: expected an integer 1–5; null, bool, float and text are invalid")
    return errors


def score_answers(answers):
    errors = answer_errors(answers)
    if errors:
        raise ValueError("; ".join(errors))
    return 2.5 * sum(
        answers[item] - 1 if i % 2 else 5 - answers[item]
        for i, item in enumerate(ITEMS, 1)
    )


def validate_final(data):
    errors = []
    for key, expected in VERSIONS.items():
        if data.get(key) != expected:
            errors.append(f"{key}: expected {expected!r}")
    for key in ("participant_id", "participant_namespace", "assessment_session_id",
                "exposure_session_id", "configuration_ref"):
        if not nonempty(data.get(key)):
            errors.append(f"{key}: required nonempty string")
    system = data.get("system_version")
    if not isinstance(system, dict) or any(
        not nonempty(system.get(k)) for k in ("application", "backend", "model")
    ):
        errors.append("system_version: application, backend and model version strings required")
    device = data.get("device")
    if not isinstance(device, dict) or device.get("platform") != "vr_headset" or not nonempty(device.get("model")):
        errors.append("device: platform='vr_headset' and model required")
    exposure = data.get("exposure")
    end = None
    if not isinstance(exposure, dict):
        errors.append("exposure: actual VR interaction record required")
    else:
        if exposure.get("kind") != "actual_vr" or exposure.get("strategy") != "S":
            errors.append("exposure: kind='actual_vr' and strategy='S' required")
        if exposure.get("interaction_performed") is not True:
            errors.append("exposure: interaction_performed must be true, not demo or retrospective viewing")
        for key in ("help", "technical_faults", "pauses"):
            if not isinstance(exposure.get(key), list):
                errors.append(f"exposure.{key}: list required; use [] only if confirmed none")
        functions = exposure.get("actual_functions")
        if not isinstance(functions, list) or not functions or any(not nonempty(x) for x in functions):
            errors.append("exposure.actual_functions: nonempty list of actually used functions required")
        if type(exposure.get("ended_early")) is not bool:
            errors.append("exposure.ended_early: explicit boolean required")
        elif exposure["ended_early"] and not nonempty(exposure.get("end_reason")):
            errors.append("exposure.end_reason: reason required for early ending")
        try:
            start, end = timestamp(exposure.get("started_at")), timestamp(exposure.get("ended_at"))
            elapsed = (end - start).total_seconds()
            if elapsed <= 0:
                errors.append("exposure: end must follow start")
            duration = exposure.get("duration_seconds")
            if type(duration) not in (int, float) or not 0 < duration <= elapsed:
                errors.append("exposure.duration_seconds: positive number no longer than elapsed time required")
        except (ValueError, TypeError):
            errors.append("exposure: valid timezone-qualified start/end timestamps required")
    prior = data.get("prior_exposure")
    if not isinstance(prior, dict) or prior.get("status") not in ("known", "unknown") or not nonempty(prior.get("description")):
        errors.append("prior_exposure: status='known'/'unknown' and factual description required")
    for key in ("saved_at", "submitted_at"):
        try:
            parsed = timestamp(data.get(key))
            if key == "submitted_at" and end is not None and parsed < end:
                errors.append("submitted_at must be at or after exposure end")
        except (ValueError, TypeError):
            errors.append(f"{key}: valid timezone-qualified timestamp required")
    errors.extend(answer_errors(data.get("answers")))
    if data.get("score") is not None and not answer_errors(data.get("answers")):
        recorded = data["score"]
        if type(recorded) not in (int, float) or recorded != score_answers(data["answers"]):
            errors.append("stored score disagrees with raw answers or is not numeric")
    if data.get("supersedes_source_sha256") is not None:
        errors.append("explicit correction/supersession requires researcher review before selection")
    return errors


def display_path(path):
    """Repository-relative POSIX path when possible; hashes carry integrity."""
    resolved = Path(path).resolve()
    try:
        return resolved.relative_to(Path.cwd().resolve()).as_posix()
    except ValueError:
        return str(resolved)


def load_record(path):
    path = Path(path).resolve()
    record = {"source_file": str(path), "source_sha256": None, "status": "invalid", "score": None, "issues": []}
    try:
        raw = path.read_bytes()
        record["source_sha256"] = hashlib.sha256(raw).hexdigest()
        record["source_file"] = display_path(path)
        # Reject duplicate JSON keys, rather than silently accepting the last value.
        def pairs_hook(pairs):
            obj = {}
            for key, value in pairs:
                if key in obj:
                    raise ValueError(f"duplicate JSON key: {key}")
                obj[key] = value
            return obj
        data = json.loads(raw, object_pairs_hook=pairs_hook,
                          parse_constant=lambda value: (_ for _ in ()).throw(ValueError(f"non-finite JSON value: {value}")))
        if not isinstance(data, dict):
            raise ValueError("top-level JSON must be an object")
    except (OSError, ValueError, UnicodeError) as exc:
        record["issues"] = [str(exc)]
        return record
    record["_data"] = data
    for key in ("participant_namespace", "participant_id", "exposure_session_id", "assessment_session_id"):
        record[key] = data.get(key)
    shape_errors = schema_errors(data, SCHEMA)
    if shape_errors:
        record["issues"] = shape_errors
        return record
    if data.get("status") == "draft":
        record["status"] = "draft"
        record["issues"] = ["Not formally submitted; never scored or imputed."]
        return record
    if data.get("status") != "final":
        record["issues"] = ["status must be draft or final"]
        return record
    errors = validate_final(data)
    record["issues"] = errors
    record["status"] = "invalid" if errors else "candidate"
    if data.get("supersedes_source_sha256") is not None:
        record["status"] = "review_required"
    return record


def add_review(record, message):
    record["status"] = "review_required"
    if message not in record["issues"]:
        record["issues"].append(message)


def semantic_fingerprint(data):
    # Export bookkeeping is not a new assessment; all experience and answer fields remain compared.
    normalized = {k: v for k, v in data.items() if k not in ("collection_slot", "saved_at", "score")}
    return json.dumps(normalized, sort_keys=True, ensure_ascii=False)


def aggregate(paths):
    records = [load_record(path) for path in paths]
    finals = [r for r in records if r.get("_data", {}).get("status") == "final"]
    people = defaultdict(list)
    assessments = defaultdict(list)
    exposures = defaultdict(list)
    for r in finals:
        namespace, person = r.get("participant_namespace"), r.get("participant_id")
        if nonempty(namespace) and nonempty(person):
            people[(namespace, person)].append(r)
        for field, groups in (("assessment_session_id", assessments), ("exposure_session_id", exposures)):
            if nonempty(namespace) and nonempty(r.get(field)):
                groups[(namespace, r[field])].append(r)
    for groups in (assessments, exposures):
        for group in groups.values():
            if len({r.get("participant_id") for r in group if nonempty(r.get("participant_id"))}) > 1:
                for r in group:
                    add_review(r, "Same namespace/session ID assigned to different participants; resolve identity conflict.")
    for group in people.values():
        sessions = {json.dumps([r.get("exposure_session_id"), r.get("assessment_session_id")], sort_keys=True)
                    for r in group}
        if len(sessions) > 1:
            for r in group:
                add_review(r, "Multiple exposure/assessment sessions for one participant; preselect a justified record, never silently average.")
            continue
        fingerprints = {semantic_fingerprint(r["_data"]) for r in group}
        if len(fingerprints) > 1:
            for r in group:
                add_review(r, "Conflicting versions for the same participant and exposure/assessment; review required.")
            continue
        candidates = [r for r in group if r["status"] == "candidate"]
        if candidates:
            primary = candidates[0]
            for r in candidates[1:]:
                r["status"] = "duplicate"
                r["duplicate_of"] = primary["source_file"]
                r["issues"] = ["Repeated export of the same recorded assessment; counted once."]
    for r in records:
        if r["status"] == "candidate":
            r["status"] = "valid"
            r["score"] = score_answers(r["_data"]["answers"])
        r.pop("_data", None)
    scores = [r["score"] for r in records if r["status"] == "valid"]
    n = len(scores)
    summary = {
        "n_input_files": len(records), "n_valid": n,
        **{f"n_{status}": sum(r["status"] == status for r in records)
           for status in ("draft", "invalid", "review_required", "duplicate")},
        "mean": statistics.mean(scores) if n else None,
        "sample_sd": statistics.stdev(scores) if n > 1 else None,
        "median": statistics.median(scores) if n else None,
        "min": min(scores) if n else None, "max": max(scores) if n else None,
        "range": [min(scores), max(scores)] if n else None,
    }
    return {"report_schema": "sus-audit-report-v1", "score_version": "brooke-original-v1",
            "summary": summary, "records": records,
            "limitations": ["Metadata are checked for completeness and consistency; actual participation cannot be verified by this program.",
                            "SUS is a 0–100 usability score, not a percentage or strategy-effect estimate.",
                            "Low scores, reported faults and early endings are not automatic exclusion criteria.",
                            "Distinct namespaces are not automatically linked; confirm participant identity before combining samples."]}


def report_markdown(report):
    s = report["summary"]
    text = ["# Selective VR SUS — collection audit", "",
            f"Input files: {s['n_input_files']}; valid unique participants: {s['n_valid']}; drafts: {s['n_draft']}; invalid: {s['n_invalid']}; review required: {s['n_review_required']}; repeated exports: {s['n_duplicate']}.", ""]
    if not s["n_valid"]:
        text.extend(["No valid completed SUS assessments. No individual or aggregate score is reported; blanks are not zero scores.", ""])
    else:
        fmt = lambda x: "not estimable" if x is None else f"{x:.2f}"
        text.extend([f"Mean: {fmt(s['mean'])}; sample SD: {fmt(s['sample_sd'])}; median: {fmt(s['median'])}; range: {fmt(s['min'])}–{fmt(s['max'])}.", ""])
    text.extend(["| Source | Status | Participant | SUS | Issues |", "|---|---|---|---|---|"])
    esc = lambda value: str(value).replace("|", "\\|").replace("\n", " ")
    for r in report["records"]:
        person = f"{r.get('participant_namespace') or 'unassigned'} / {r.get('participant_id') or 'unassigned'}"
        score = "—" if r["score"] is None else f"{r['score']:.1f}"
        text.append(f"| {esc(r['source_file'])} | {r['status']} | {esc(person)} | {score} | {esc('; '.join(r['issues']))} |")
    text.extend(["", "All original file paths and SHA-256 values are recorded in report.json.", ""])
    text.extend(f"- {limitation}" for limitation in report["limitations"])
    return "\n".join(text) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", nargs="+", required=True, type=Path, help="Explicit original JSON files; no automatic data discovery")
    parser.add_argument("--output", required=True, type=Path, help="A new output directory; existing directories are never overwritten")
    args = parser.parse_args(argv)
    if args.output.exists():
        parser.error("output directory already exists; choose a new path to preserve the prior audit")
    report = aggregate(args.input)
    report["generated_at"] = datetime.now(timezone.utc).isoformat()
    report["scorer_file"] = display_path(Path(__file__))
    report["scorer_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report["schema_file"] = display_path(SCHEMA_PATH)
    report["schema_sha256"] = hashlib.sha256(SCHEMA_PATH.read_bytes()).hexdigest()
    try:
        args.output.mkdir(parents=True, exist_ok=False)
    except OSError as exc:
        parser.error(str(exc))
    (args.output / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    (args.output / "report.md").write_text(report_markdown(report), encoding="utf-8")
    print(json.dumps(report["summary"], ensure_ascii=False, allow_nan=False))
    return 2 if report["summary"]["n_invalid"] or report["summary"]["n_review_required"] else 0


if __name__ == "__main__":
    sys.exit(main())
