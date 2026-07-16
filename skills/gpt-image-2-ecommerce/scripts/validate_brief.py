#!/usr/bin/env python3
"""Validate the minimum structure of an ecommerce image brief."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


ALLOWED_TEXT_POLICIES = {"none", "copy_safe_area", "exact_user_supplied_text"}


def nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def nonempty_string_list(value: Any) -> bool:
    return (
        isinstance(value, list)
        and bool(value)
        and all(nonempty_string(item) for item in value)
    )


def validate(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["root must be a JSON object"]

    product = data.get("product")
    if not isinstance(product, dict):
        errors.append("product must be an object")
    else:
        for field in ("name", "category", "actual_use"):
            if not nonempty_string(product.get(field)):
                errors.append(f"product.{field} must be a non-empty string")
        if not nonempty_string_list(product.get("invariants")):
            errors.append("product.invariants must be a non-empty list of strings")
        included_items = product.get("included_items")
        if not isinstance(included_items, list) or not all(
            nonempty_string(item) for item in included_items
        ):
            errors.append("product.included_items must be a list of strings")

    claims = data.get("verified_claims")
    if not isinstance(claims, list):
        errors.append("verified_claims must be a list; use [] when there are no claims")
    else:
        for index, claim in enumerate(claims):
            if not isinstance(claim, dict):
                errors.append(f"verified_claims[{index}] must be an object")
                continue
            if not nonempty_string(claim.get("claim")):
                errors.append(f"verified_claims[{index}].claim must be a non-empty string")
            if not nonempty_string(claim.get("source")):
                errors.append(f"verified_claims[{index}].source must be a non-empty string")

    deliverables = data.get("deliverables")
    if not isinstance(deliverables, list) or not deliverables:
        errors.append("deliverables must be a non-empty list")
    else:
        seen_ids: set[str] = set()
        for index, deliverable in enumerate(deliverables):
            prefix = f"deliverables[{index}]"
            if not isinstance(deliverable, dict):
                errors.append(f"{prefix} must be an object")
                continue
            for field in ("id", "job", "placement", "aspect_ratio"):
                if not nonempty_string(deliverable.get(field)):
                    errors.append(f"{prefix}.{field} must be a non-empty string")
            item_id = deliverable.get("id")
            if nonempty_string(item_id):
                if item_id in seen_ids:
                    errors.append(f"{prefix}.id duplicates {item_id!r}")
                seen_ids.add(item_id)
            policy = deliverable.get("text_policy")
            if policy not in ALLOWED_TEXT_POLICIES:
                allowed = ", ".join(sorted(ALLOWED_TEXT_POLICIES))
                errors.append(f"{prefix}.text_policy must be one of: {allowed}")

    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print(f"Usage: {Path(sys.argv[0]).name} BRIEF.json", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"ERROR: file not found: {path}", file=sys.stderr)
        return 2
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read valid JSON from {path}: {exc}", file=sys.stderr)
        return 2

    errors = validate(data)
    if errors:
        print(f"INVALID: {path}", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"VALID: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
