#!/usr/bin/env python3
"""Verify tutorial image manifests, published hashes, and MDX references."""

import argparse
import hashlib
import pathlib
import re
import sys

import yaml

HASH = re.compile(r"^[0-9a-f]{64}$")
SAFE_FILE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*\.(png|jpe?g|webp)$")
KINDS = {"terminal", "web", "application", "photo"}


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def verify(slug, content_dir, public_dir, minimum, allow_blocked):
    errors = []
    tutorial_dir = content_dir / "tutorials" / slug
    manifest_path = tutorial_dir / "media.yaml"
    image_dir = public_dir / "tutorials" / slug
    if not manifest_path.is_file():
        return [f"{slug}: missing {manifest_path}"]
    manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(manifest, dict):
        return [f"{slug}: media.yaml must contain a mapping"]

    if manifest.get("slug") != slug:
        errors.append(f"{slug}: manifest slug does not match")
    status = manifest.get("status")
    if status not in {"complete", "partial", "blocked"}:
        errors.append(f"{slug}: status must be complete, partial, or blocked")
    if not manifest.get("captured_at"):
        errors.append(f"{slug}: captured_at is required (the review date for blocked captures)")
    if not isinstance(manifest.get("environment"), dict) or not manifest["environment"]:
        errors.append(f"{slug}: environment must be a non-empty mapping")
    captures = manifest.get("captures")
    if not isinstance(captures, list):
        errors.append(f"{slug}: captures must be a list")
        captures = []
    if status != "complete" and not str(manifest.get("blocked_reason", "")).strip():
        errors.append(f"{slug}: partial/blocked status requires blocked_reason")
    if status == "blocked" and captures:
        errors.append(f"{slug}: blocked manifests cannot claim captures")
    if status == "complete" and len(captures) < minimum:
        errors.append(f"{slug}: complete status has fewer than {minimum} captures")

    published_hashes = set()
    original_hashes = set()
    manifest_files = set()
    for index, capture in enumerate(captures):
        label = f"{slug}.captures[{index}]"
        if not isinstance(capture, dict):
            errors.append(f"{label}: must be a mapping")
            continue
        filename = capture.get("file")
        if not isinstance(filename, str) or not SAFE_FILE.fullmatch(filename):
            errors.append(f"{label}.file: use a safe PNG/JPEG/WebP filename")
            continue
        manifest_files.add(filename)
        if capture.get("kind") not in KINDS:
            errors.append(f"{label}.kind: must be one of {sorted(KINDS)}")
        if not str(capture.get("source", "")).strip():
            errors.append(f"{label}.source: actual URL or command is required")
        if not isinstance(capture.get("steps"), list) or not capture["steps"]:
            errors.append(f"{label}.steps: actual capture steps are required")
        if not isinstance(capture.get("transformations"), list):
            errors.append(f"{label}.transformations: use a list, empty when untouched")
        original_hash = capture.get("original_sha256")
        published_hash = capture.get("published_sha256")
        if not isinstance(original_hash, str) or not HASH.fullmatch(original_hash):
            errors.append(f"{label}.original_sha256: 64 lowercase hex characters required")
        elif original_hash in original_hashes:
            errors.append(f"{label}: duplicate original capture hash")
        else:
            original_hashes.add(original_hash)
        if not isinstance(published_hash, str) or not HASH.fullmatch(published_hash):
            errors.append(f"{label}.published_sha256: 64 lowercase hex characters required")
        elif published_hash in published_hashes:
            errors.append(f"{label}: duplicate published image hash")
        else:
            published_hashes.add(published_hash)
        image_path = image_dir / filename
        if not image_path.is_file():
            errors.append(f"{label}: missing published image {image_path}")
        elif isinstance(published_hash, str) and sha256(image_path) != published_hash:
            errors.append(f"{label}: published_sha256 does not match {filename}")

    referenced_files = set()
    image_pattern = re.compile(r"!\[[^\]]*\]\(/tutorials/" + re.escape(slug) + r"/([^\s)]+)")
    languages = []
    for language in ("en", "zh"):
        mdx_path = tutorial_dir / f"{language}.mdx"
        if not mdx_path.is_file():
            continue
        languages.append(language)
        body = mdx_path.read_text(encoding="utf-8")
        if "unsplash.com" in body.lower():
            errors.append(f"{slug}/{language}.mdx: Unsplash reference remains")
        for filename in image_pattern.findall(body):
            referenced_files.add(filename)
            if not (image_dir / filename).is_file():
                errors.append(f"{slug}/{language}.mdx: missing referenced image {filename}")
    if not languages:
        errors.append(f"{slug}: no en.mdx or zh.mdx found")
    for filename in sorted(manifest_files - referenced_files):
        errors.append(f"{slug}: published capture is not referenced by MDX: {filename}")
    if image_dir.is_dir():
        actual_files = {path.name for path in image_dir.iterdir() if path.is_file() and SAFE_FILE.fullmatch(path.name)}
        for filename in sorted(actual_files - manifest_files):
            errors.append(f"{slug}: image is not documented in media.yaml: {filename}")

    if status != "complete" and not allow_blocked:
        errors.append(f"{slug}: acceptance incomplete ({status}, {len(captures)}/{minimum} images)")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slugs", nargs="+")
    parser.add_argument("--content-dir", type=pathlib.Path, required=True)
    parser.add_argument("--public-dir", type=pathlib.Path, required=True)
    parser.add_argument("--minimum", type=int, default=3)
    parser.add_argument("--allow-blocked", action="store_true", help="Validate truthful partial/blocked manifests without accepting them as complete")
    args = parser.parse_args()
    if args.minimum < 1:
        parser.error("--minimum must be positive")
    errors = []
    for slug in args.slugs:
        errors.extend(verify(slug, args.content_dir, args.public_dir, args.minimum, args.allow_blocked))
    if errors:
        for error in errors:
            print(f"MEDIA-GATE: {error}", file=sys.stderr)
        return 1
    print(f"MEDIA-GATE: PASS ({len(args.slugs)} manifests; structural validation only)")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, yaml.YAMLError) as error:
        print(f"MEDIA-GATE: {error}", file=sys.stderr)
        sys.exit(1)
