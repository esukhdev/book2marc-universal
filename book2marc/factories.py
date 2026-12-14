"""Factories for new Book2MARC documents.

Factories create draft or provisional data only. They never assign institution-specific
item values such as barcodes, branches, item types, or shelving locations.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from uuid import uuid4


def _timestamp() -> str:
    return datetime.now(timezone.utc).isoformat()


def create_bibliographic_record(
    main_title: str,
    *,
    record_id: str | None = None,
    manifestation_id: str | None = None,
    record_status: str = "draft",
) -> dict[str, Any]:
    """Create a minimally complete bibliographic record for a manifestation."""
    if not isinstance(main_title, str) or not main_title.strip():
        raise ValueError("main_title must be a non-empty string")
    if record_status not in {"draft", "provisional", "review_required"}:
        raise ValueError("New records must start as draft, provisional, or review_required")

    now = _timestamp()
    return {
        "schema_version": "0.1.0",
        "record_id": record_id or str(uuid4()),
        "record_status": record_status,
        "manifestation_id": manifestation_id or str(uuid4()),
        "identifiers": [],
        "title": {"main_title": main_title.strip()},
        "responsibility_statements": [],
        "publication": [],
        "series": [],
        "languages": [],
        "agents": [],
        "subjects": [],
        "classifications": [],
        "provenance": [],
        "item_ids": [],
        "created_at": now,
        "updated_at": now,
    }


def create_item(
    manifestation_id: str,
    *,
    item_id: str | None = None,
    item_status: str = "provisional",
) -> dict[str, Any]:
    """Create a copy-level item without inventing local library values."""
    if not isinstance(manifestation_id, str) or not manifestation_id.strip():
        raise ValueError("manifestation_id must be a non-empty string")
    if item_status not in {
        "provisional", "available", "on_loan", "missing",
        "withdrawn", "restricted", "other",
    }:
        raise ValueError("Unsupported item_status")
    return {
        "schema_version": "0.1.0",
        "item_id": item_id or str(uuid4()),
        "manifestation_id": manifestation_id,
        "barcode": None,
        "call_number": None,
        "branch_code": None,
        "shelving_location": None,
        "item_type": None,
        "copy_number": None,
        "item_status": item_status,
        "price": None,
        "currency": None,
        "notes": None,
    }


def create_library_profile(
    profile_id: str,
    name: str,
    *,
    bibliographic_format: str = "MARC21",
    cataloguing_code: str = "RDA",
    classification_scheme: str = "DDC",
    classification_edition: str | None = "23",
    subject_heading_scheme: str = "LCSH",
    cutter_table: str = "Cutter-Sanborn Three-Figure",
) -> dict[str, Any]:
    """Create a configurable profile with project defaults and empty local rules."""
    if not profile_id.strip() or not name.strip():
        raise ValueError("profile_id and name must be non-empty strings")
    return {
        "schema_version": "0.1.0",
        "profile_id": profile_id,
        "name": name,
        "description": None,
        "standards": {
            "bibliographic_format": bibliographic_format,
            "cataloguing_code": cataloguing_code,
            "classification_scheme": classification_scheme,
            "classification_edition": classification_edition,
            "subject_heading_scheme": subject_heading_scheme,
            "cutter_table": cutter_table,
        },
        "local_rules": {
            "branch_codes": [],
            "item_types": [],
            "shelving_locations": [],
            "barcode_policy": None,
            "call_number_policy": None,
            "marc_field_overrides": {},
        },
        "extensions": {},
    }
