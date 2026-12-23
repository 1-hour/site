#!/usr/bin/env python3
"""Validate human-maintained fact evidence before a tutorial is published."""

import argparse
import datetime as dt
import pathlib
import re
import subprocess
import sys
from urllib.parse import urlparse

import yaml

RISK_TYPES = {"price", "version", "shortcut", "ui", "feature"}
BASIS_TYPES = {"real_case", "hands_on"}
DATE_FIELDS = {"reviewed_at", "accessed_at", "review_after"}


class ValidationError(ValueError):
    pass


def require(condition, message, errors):
    if not condition:
        errors.append(message)


def iso_date(value):
    if isinstance(value, dt.datetime):
        return value.date().isoformat()
    if isinstance(value, dt.date):
        return value.isoformat()
    if isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        try:
            dt.date.fromisoformat(value)
            return value
        except ValueError:
            return None
    return None


def validate_sources(sources, label, errors):
    require(isinstance(sources, list) and sources, f"{label}: at least one source is required", errors)
    if not isinstance(sources, list):
        return
    for index, source in enumerate(sources):
        prefix = f"{label}.sources[{index}]"
        require(isinstance(source, dict), f"{prefix}: must be a mapping", errors)
        if not isinstance(source, dict):
            continue
        url = source.get("url")
        parsed = urlparse(url) if isinstance(url, str) else None
        require(parsed and parsed.scheme in {"http", "https"} and parsed.netloc, f"{prefix}.url: an HTTP(S) source URL is required", errors)
        require(iso_date(source.get("accessed_at")), f"{prefix}.accessed_at: use YYYY-MM-DD", errors)


def validate_fact_check(fact_check, content_dir=None, slug=None):
    errors = []
    require(isinstance(fact_check, dict), "fact_check is required", errors)
    if not isinstance(fact_check, dict):
        return errors

    require(isinstance(fact_check.get("reviewer"), str) and fact_check["reviewer"].strip(), "fact_check.reviewer is required", errors)
    require(iso_date(fact_check.get("reviewed_at")), "fact_check.reviewed_at: use YYYY-MM-DD", errors)
    require(fact_check.get("coverage_complete") is True, "fact_check.coverage_complete must be true after human review", errors)

    basis = fact_check.get("basis")
    require(isinstance(basis, dict), "fact_check.basis is required for the Chinese version", errors)
    if isinstance(basis, dict):
        require(basis.get("type") in BASIS_TYPES, "fact_check.basis.type must be real_case or hands_on", errors)
        require(isinstance(basis.get("note"), str) and basis["note"].strip(), "fact_check.basis.note must describe the real case or hands-on record", errors)
        evidence = basis.get("evidence")
        require(isinstance(evidence, str) and evidence.strip(), "fact_check.basis.evidence must link the original case or identify a private hands-on record", errors)
        if basis.get("type") == "real_case":
            parsed = urlparse(evidence) if isinstance(evidence, str) else None
            require(parsed and parsed.scheme in {"http", "https"} and parsed.netloc, "real_case basis.evidence must be the original case URL", errors)

    claims = fact_check.get("claims")
    require(isinstance(claims, list) and claims, "fact_check.claims must contain the reviewed assertions", errors)
    if not isinstance(claims, list):
        claims = []

    languages = []
    bodies = {}
    if content_dir is not None and slug:
        for language in ("en", "zh"):
            path = content_dir / "tutorials" / slug / f"{language}.mdx"
            if path.is_file():
                languages.append(language)
                bodies[language] = path.read_text(encoding="utf-8")
        require(bool(languages), f"{slug}: no en.mdx or zh.mdx found", errors)

    claim_ids = set()
    for index, claim in enumerate(claims):
        prefix = f"fact_check.claims[{index}]"
        require(isinstance(claim, dict), f"{prefix}: must be a mapping", errors)
        if not isinstance(claim, dict):
            continue
        claim_id = claim.get("id")
        require(isinstance(claim_id, str) and re.fullmatch(r"[a-z0-9][a-z0-9-]*", claim_id), f"{prefix}.id: use kebab-case", errors)
        if isinstance(claim_id, str):
            require(claim_id not in claim_ids, f"{prefix}.id: duplicate {claim_id}", errors)
            claim_ids.add(claim_id)
        require(claim.get("type") in RISK_TYPES, f"{prefix}.type must be one of {sorted(RISK_TYPES)}", errors)
        require(isinstance(claim.get("claim"), str) and claim["claim"].strip(), f"{prefix}.claim must state the assertion being checked", errors)
        validate_sources(claim.get("sources"), prefix, errors)
        if claim.get("type") in {"price", "version"}:
            require(iso_date(claim.get("review_after")), f"{prefix}.review_after: required for price/version claims", errors)
        if bodies:
            anchors = claim.get("anchors")
            require(isinstance(anchors, dict), f"{prefix}.anchors must contain exact text for {', '.join(languages)}", errors)
            if isinstance(anchors, dict):
                for language in languages:
                    anchor = anchors.get(language)
                    require(isinstance(anchor, str) and anchor.strip(), f"{prefix}.anchors.{language} is required", errors)
                    if isinstance(anchor, str) and anchor and anchor not in bodies[language]:
                        errors.append(f"{prefix}.anchors.{language}: exact text not found in {language}.mdx")
    return errors


def load_yaml(path):
    with path.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def find_topic(topics_path, slug):
    data = load_yaml(topics_path)
    for item in data.get("queue", []):
        if item.get("slug") == slug:
            return item
    raise ValidationError(f"topic not found: {slug}")


def validate_topic(topics_path, slug):
    item = find_topic(topics_path, slug)
    return validate_fact_check(item.get("fact_check"))


def validate_tutorial(topics_path, content_dir, slug):
    item = find_topic(topics_path, slug)
    meta_path = content_dir / "tutorials" / slug / "meta.yaml"
    if not meta_path.is_file():
        return [f"missing {meta_path}"]
    meta = load_yaml(meta_path)
    errors = validate_fact_check(meta.get("fact_check"), content_dir, slug)
    if meta.get("fact_check") != item.get("fact_check"):
        errors.append("meta.yaml fact_check does not match the human-maintained topics.yaml record")
    return errors


def merge_topic_evidence(topics_path, content_dir, slug):
    item = find_topic(topics_path, slug)
    errors = validate_fact_check(item.get("fact_check"))
    if errors:
        return errors
    meta_path = content_dir / "tutorials" / slug / "meta.yaml"
    if not meta_path.is_file():
        return [f"missing {meta_path}"]
    meta = load_yaml(meta_path)
    meta["fact_check"] = item["fact_check"]
    with meta_path.open("w", encoding="utf-8") as handle:
        yaml.safe_dump(meta, handle, allow_unicode=True, sort_keys=False)
    return []


def new_tutorial_slugs(content_dir):
    result = subprocess.run(
        ["git", "-C", str(content_dir), "status", "--porcelain", "--", "tutorials"],
        check=True,
        capture_output=True,
        text=True,
    )
    slugs = set()
    for line in result.stdout.splitlines():
        status, path = line[:2], line[3:]
        if "?" not in status and "A" not in status:
            continue
        parts = pathlib.PurePath(path).parts
        if status == "??" and len(parts) == 2 and parts[0] == "tutorials":
            # Git collapses a fully untracked tutorial to its directory by default.
            slugs.add(parts[1])
        elif len(parts) == 3 and parts[0] == "tutorials" and parts[2] == "meta.yaml":
            slugs.add(parts[1])
    return sorted(slugs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["topic", "merge", "tutorial", "new"])
    parser.add_argument("slug", nargs="?")
    parser.add_argument("content_dir", nargs="?", type=pathlib.Path)
    parser.add_argument("--topics", type=pathlib.Path, default=pathlib.Path(__file__).resolve().parents[1] / "topics.yaml")
    args = parser.parse_args()

    content_dir = args.content_dir
    if args.command == "new" and content_dir is None and args.slug:
        content_dir = pathlib.Path(args.slug)
    if args.command == "topic":
        errors = validate_topic(args.topics, args.slug or "")
    elif args.command in {"merge", "tutorial"}:
        if not args.slug or content_dir is None:
            parser.error(f"{args.command} requires slug and content_dir")
        errors = merge_topic_evidence(args.topics, content_dir, args.slug) if args.command == "merge" else validate_tutorial(args.topics, content_dir, args.slug)
    else:
        if content_dir is None:
            parser.error("new requires content_dir")
        errors = []
        for slug in new_tutorial_slugs(content_dir):
            errors.extend(f"{slug}: {error}" for error in validate_tutorial(args.topics, content_dir, slug))

    if errors:
        for error in errors:
            print(f"FACT-GATE: {error}", file=sys.stderr)
        return 1
    print("FACT-GATE: PASS")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, yaml.YAMLError, ValidationError, subprocess.CalledProcessError) as error:
        print(f"FACT-GATE: {error}", file=sys.stderr)
        sys.exit(1)
