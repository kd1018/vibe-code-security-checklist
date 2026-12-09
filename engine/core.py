"""Check registry loading, validation, and technology-based selection."""

from __future__ import annotations

import json
import os

from . import schema

_REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKS_DIR = os.path.join(_REPO_ROOT, "checks")
SCHEMAS_FILE = os.path.join(_REPO_ROOT, "schemas", "schemas.json")

SEVERITIES = ["CRITICAL", "HIGH", "MEDIUM", "LOW", "INFORMATIONAL"]
SEVERITY_WEIGHTS = {"CRITICAL": 10, "HIGH": 5, "MEDIUM": 2, "LOW": 1, "INFORMATIONAL": 0}
STATUSES = ["PASS", "FAIL", "NOT_APPLICABLE", "NOT_VERIFIED", "INFORMATIONAL"]


class RegistryError(ValueError):
    pass


def load_schemas(path=None):
    with open(path or SCHEMAS_FILE, "r", encoding="utf-8") as fh:
        return json.load(fh)


def _iter_check_files(checks_dir):
    for root, _dirs, files in os.walk(checks_dir):
        for name in sorted(files):
            if name.endswith(".json"):
                yield os.path.join(root, name)


def load_registry(checks_dir=None, validate_schema=True):
    """Load every check definition. Returns (checks_by_id, errors).

    Each JSON file holds {"domain": str, "notes": [str], "checks": [check, ...]}.
    IDs must be unique across all files; duplicates are registry errors.
    """
    checks_dir = checks_dir or CHECKS_DIR
    check_schema = load_schemas()["check"] if validate_schema else None
    checks = {}
    errors = []
    for path in _iter_check_files(checks_dir):
        rel = os.path.relpath(path, checks_dir)
        try:
            with open(path, "r", encoding="utf-8") as fh:
                payload = json.load(fh)
        except (OSError, json.JSONDecodeError) as exc:
            errors.append("%s: unreadable JSON (%s)" % (rel, exc))
            continue
        for entry in payload.get("checks", []):
            cid = entry.get("id", "<missing>")
            if check_schema is not None:
                for err in schema.validate(entry, check_schema, path="%s:%s" % (rel, cid)):
                    errors.append(err)
            if cid in checks:
                errors.append("duplicate check id %r in %s (first seen in %s)"
                              % (cid, rel, checks[cid]["_source"]))
                continue
            entry = dict(entry)
            entry["_source"] = rel
            checks[cid] = entry
    return checks, errors


def select_checks(checks, profile):
    """Choose applicable checks for a discovery profile.

    A check with no `technologies` applies universally. Otherwise it applies
    when at least one of its technologies was detected in the profile.
    Returns (applicable, skipped) where skipped entries carry the reason.
    """
    detected = set(profile.get("technologies", []))
    applicable, skipped = [], []
    for cid in sorted(checks):
        check = checks[cid]
        required = check.get("technologies") or []
        if not required:
            applicable.append(check)
            continue
        matched = sorted(set(required) & detected)
        if matched:
            applicable.append(check)
        else:
            skipped.append({
                "check_id": cid,
                "reason": "requires technology not detected: %s" % ", ".join(required),
            })
    return applicable, skipped
