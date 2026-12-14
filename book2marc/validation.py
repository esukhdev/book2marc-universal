"""JSON Schema and basic semantic validation for Book2MARC records."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

_SCHEMA_DIR = Path(__file__).parent / "schemas"
_SCHEMA_FILES = {
    "bibliographic_record": "bibliographic-record.schema.json",
    "item": "item.schema.json",
    "library_profile": "library-profile.schema.json",
}


@dataclass(frozen=True)
class ValidationIssue:
    code: str
    message: str
    path: str
    severity: str = "error"


@dataclass(frozen=True)
class ValidationReport:
    is_valid: bool
    schema_name: str
    checked_at: str
    issues: tuple[ValidationIssue, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "is_valid": self.is_valid,
            "schema_name": self.schema_name,
            "checked_at": self.checked_at,
            "issues": [asdict(issue) for issue in self.issues],
        }


def load_schema(schema_name: str) -> dict[str, Any]:
    """Load a bundled schema by its public name."""
    try:
        filename = _SCHEMA_FILES[schema_name]
    except KeyError as exc:
        raise ValueError(f"Unknown schema name: {schema_name}") from exc
    with (_SCHEMA_DIR / filename).open(encoding="utf-8") as stream:
        return json.load(stream)


def _isbn10_is_valid(value: str) -> bool:
    compact = value.replace("-", "").replace(" ", "").upper()
    if len(compact) != 10 or not compact[:9].isdigit() or not (compact[9].isdigit() or compact[9] == "X"):
        return False
    total = sum((10 - index) * (10 if char == "X" else int(char)) for index, char in enumerate(compact))
    return total % 11 == 0


def _isbn13_is_valid(value: str) -> bool:
    compact = value.replace("-", "").replace(" ", "")
    if len(compact) != 13 or not compact.isdigit():
        return False
    total = sum(int(char) * (1 if index % 2 == 0 else 3) for index, char in enumerate(compact[:12]))
    return (10 - total % 10) % 10 == int(compact[12])


def validate_document(document: dict[str, Any], schema_name: str) -> ValidationReport:
    """Validate a JSON document against a bundled Book2MARC schema.

    Validation checks structure and selected local semantics. It does not certify
    cataloguing correctness or replace librarian review.
    """
    schema = load_schema(schema_name)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    issues = [
        ValidationIssue(
            code="schema_validation_error",
            message=error.message,
            path="/" + "/".join(str(part) for part in error.absolute_path),
        )
        for error in sorted(validator.iter_errors(document), key=lambda err: list(map(str, err.absolute_path)))
    ]

    if schema_name == "bibliographic_record" and isinstance(document, dict):
        identifiers = document.get("identifiers", [])
        if isinstance(identifiers, list):
            for index, identifier in enumerate(identifiers):
                if not isinstance(identifier, dict):
                    continue
                scheme = identifier.get("scheme")
                value = identifier.get("value", "")
                if not isinstance(value, str):
                    continue
                if scheme == "isbn_10" and not _isbn10_is_valid(value):
                    issues.append(ValidationIssue("invalid_isbn10_checksum", "ISBN-10 checksum is invalid.", f"/identifiers/{index}/value"))
                elif scheme == "isbn_13" and not _isbn13_is_valid(value):
                    issues.append(ValidationIssue("invalid_isbn13_checksum", "ISBN-13 checksum is invalid.", f"/identifiers/{index}/value"))

        # Confidence and verification are intentionally separate concepts.
        provenance = document.get("provenance", [])
        if isinstance(provenance, list):
            for index, source in enumerate(provenance):
                if not isinstance(source, dict):
                    continue
                if (
                    source.get("source_type") == "ai_generated"
                    and source.get("verification") != "librarian_verified"
                    and document.get("record_status") == "approved"
                ):
                        issues.append(ValidationIssue(
                            "ai_metadata_requires_review",
                            "AI-generated metadata must be librarian-verified before the record is approved.",
                            f"/provenance/{index}/verification",
                        ))

    return ValidationReport(
        is_valid=not any(issue.severity == "error" for issue in issues),
        schema_name=schema_name,
        checked_at=datetime.now(UTC).isoformat(),
        issues=tuple(issues),
    )


def validate_bibliographic_record(record: dict[str, Any]) -> ValidationReport:
    return validate_document(record, "bibliographic_record")


def validate_item(item: dict[str, Any]) -> ValidationReport:
    return validate_document(item, "item")


def validate_library_profile(profile: dict[str, Any]) -> ValidationReport:
    return validate_document(profile, "library_profile")
