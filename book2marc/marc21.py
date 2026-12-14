"""MARC21 mapping, validation and export services.

Maps supplied metadata only. It does not invent authority data, local item values,
classification numbers, publication facts or fixed-field coding.
"""
from __future__ import annotations

from datetime import UTC, datetime
from io import BytesIO
from typing import Any

from .validation import ValidationIssue, ValidationReport

try:
    from pymarc import Field, Record, Subfield, MARCReader
except ImportError:  # optional dependency
    Field = Record = Subfield = MARCReader = None  # type: ignore[assignment,misc]


def _require_pymarc() -> None:
    if Record is None:
        raise ImportError("Install MARC support with: pip install 'book2marc[marc]'")


def _add(record: Any, tag: str, values: list[tuple[str, str | None]],
         indicators: tuple[str, str] = (" ", " ")) -> None:
    subfields = [Subfield(code, value.strip()) for code, value in values
                 if isinstance(value, str) and value.strip()]
    if subfields:
        record.add_field(Field(tag=tag, indicators=list(indicators), subfields=subfields))


def _map_classification(marc: Any, item: dict[str, Any]) -> None:
    scheme = str(item.get("scheme", "")).upper()
    notation = item.get("notation")
    if not isinstance(notation, str) or not notation.strip():
        return
    if scheme in {"DDC", "DEWEY", "DEWEY DECIMAL CLASSIFICATION"}:
        values = [("a", notation), ("2", str(item["edition"]) if item.get("edition") else None)]
        _add(marc, "082", values, ("0", "4"))
    elif scheme in {"LCC", "LIBRARY OF CONGRESS CLASSIFICATION"}:
        _add(marc, "050", [("a", notation)], (" ", "4"))
    elif scheme in {"UDC", "UNIVERSAL DECIMAL CLASSIFICATION"}:
        _add(marc, "080", [("a", notation)])


def _map_subject(marc: Any, item: dict[str, Any]) -> None:
    label = item.get("label")
    if not isinstance(label, str) or not label.strip():
        return
    scheme = str(item.get("scheme") or "").upper()
    if scheme in {"LCSH", "LIBRARY OF CONGRESS SUBJECT HEADINGS"}:
        _add(marc, "650", [("a", label)], (" ", "0"))
    elif scheme in {"SEARS", "SEARS LIST OF SUBJECT HEADINGS"}:
        _add(marc, "650", [("a", label), ("2", "sears")], (" ", "7"))
    else:
        _add(marc, "653", [("a", label)])


def bibliographic_record_to_marc(record_data: dict[str, Any], *,
                                  leader: str | None = None,
                                  control_number: str | None = None) -> Any:
    """Convert a canonical JSON manifestation record into a pymarc Record."""
    _require_pymarc()
    if not isinstance(record_data, dict):
        raise TypeError("record_data must be a dictionary")
    title = record_data.get("title")
    if not isinstance(title, dict) or not isinstance(title.get("main_title"), str) or not title["main_title"].strip():
        raise ValueError("record_data.title.main_title is required")

    marc = Record(force_utf8=True)
    if leader is not None:
        if len(leader) != 24:
            raise ValueError("MARC21 leader must contain exactly 24 characters")
        marc.leader = leader
    if len(str(marc.leader)) != 24:
        raise ValueError("pymarc produced an invalid default leader")

    number = control_number or record_data.get("record_id")
    if isinstance(number, str) and number.strip():
        marc.add_field(Field(tag="001", data=number.strip()))

    # Fill characters signal unknown coding. A library profile/librarian must
    # replace this placeholder before a production catalogue import.
    marc.add_field(Field(tag="008", data="|" * 40))

    for identifier in record_data.get("identifiers", []):
        if isinstance(identifier, dict) and identifier.get("scheme") in {"isbn_10", "isbn_13"}:
            _add(marc, "020", [("a", identifier.get("value"))])

    languages = record_data.get("languages", [])
    if languages:
        _add(marc, "041", [("a", str(languages[0]))])

    agents = record_data.get("agents", [])
    author = next((a for a in agents if isinstance(a, dict) and
                   any(str(role).lower() in {"author", "creator"} for role in a.get("roles", []))), None)
    if author and isinstance(author.get("name"), str):
        if author.get("agent_type", "person") == "person":
            _add(marc, "100", [("a", author["name"])], ("1", " "))
        else:
            _add(marc, "110", [("a", author["name"])], ("2", " "))

    values = [("a", title["main_title"])]
    if title.get("subtitle"):
        values.append(("b", str(title["subtitle"])))
    statements = record_data.get("responsibility_statements", [])
    if statements and isinstance(statements[0], dict):
        values.append(("c", statements[0].get("statement")))
    _add(marc, "245", values, ("0", "0"))

    if record_data.get("edition_statement"):
        _add(marc, "250", [("a", record_data["edition_statement"])])

    for publication in record_data.get("publication", []):
        if isinstance(publication, dict):
            _add(marc, "264", [("a", publication.get("place")),
                               ("b", publication.get("publisher")),
                               ("c", publication.get("date"))], (" ", "1"))

    physical = record_data.get("physical_description") or {}
    if isinstance(physical, dict):
        _add(marc, "300", [("a", physical.get("extent")),
                           ("b", physical.get("illustrations")),
                           ("c", physical.get("dimensions"))])

    for series in record_data.get("series", []):
        if isinstance(series, dict):
            _add(marc, "490", [("a", series.get("title")),
                               ("v", series.get("numbering"))], ("1", " "))

    for item in record_data.get("classifications", []):
        if isinstance(item, dict):
            _map_classification(marc, item)
    for item in record_data.get("subjects", []):
        if isinstance(item, dict):
            _map_subject(marc, item)
    return marc


def validate_marc_record(record: Any) -> ValidationReport:
    """Check basic MARC21 leader, tag, control-field and subfield structure."""
    _require_pymarc()
    issues: list[ValidationIssue] = []
    if not isinstance(record, Record):
        issues.append(ValidationIssue("invalid_marc_object", "Expected a pymarc Record.", "/"))
    else:
        if len(str(record.leader)) != 24:
            issues.append(ValidationIssue("invalid_leader_length", "Leader must contain 24 characters.", "/leader"))
        seen: set[str] = set()
        for index, field in enumerate(record.fields):
            tag = field.tag
            path = f"/fields/{index}"
            if not isinstance(tag, str) or len(tag) != 3 or not tag.isdigit():
                issues.append(ValidationIssue("invalid_tag", "Tag must contain three digits.", path + "/tag"))
                continue
            if tag < "010":
                if not field.is_control_field():
                    issues.append(ValidationIssue("invalid_control_field", "Tags 001-009 must be control fields.", path))
                if tag in seen:
                    issues.append(ValidationIssue("duplicate_control_field", "Duplicate control field " + tag, path))
                seen.add(tag)
                if tag == "008" and len(field.data) != 40:
                    issues.append(ValidationIssue("invalid_008_length", "Field 008 must contain 40 characters.", path))
            else:
                if field.is_control_field():
                    issues.append(ValidationIssue("invalid_data_field", "Tags 010-999 must be data fields.", path))
                if len(field.indicators) != 2:
                    issues.append(ValidationIssue("invalid_indicators", "Data fields require two indicators.", path))
                for subfield in field.subfields:
                    if not isinstance(subfield.code, str) or len(subfield.code) != 1:
                        issues.append(ValidationIssue("invalid_subfield_code", "Subfield code must be one character.", path))
    return ValidationReport(not issues, "marc21", datetime.now(UTC).isoformat(), tuple(issues))


def export_mrc(record: Any) -> bytes:
    """Serialise a structurally valid MARC record as ISO 2709 bytes."""
    _require_pymarc()
    report = validate_marc_record(record)
    if not report.is_valid:
        raise ValueError("MARC record failed structural validation: " +
                         "; ".join(issue.message for issue in report.issues))
    return record.as_marc()


def export_mrk(record: Any) -> str:
    """Export a readable MARCEdit-style mnemonic record."""
    _require_pymarc()
    report = validate_marc_record(record)
    if not report.is_valid:
        raise ValueError("MARC record failed structural validation")
    lines = ["=LDR  " + str(record.leader)]
    for field in record.fields:
        if field.is_control_field():
            lines.append("=" + field.tag + "  " + field.data)
        else:
            line = "=" + field.tag + "  " + "".join(field.indicators)
            for subfield in field.subfields:
                value = subfield.value.replace("\\\\", "\\\\\\\\").replace("$", "\\\\$")
                line += "$" + subfield.code + value
            lines.append(line)
    return "\\n".join(lines) + "\\n"


def read_mrc(data: bytes) -> list[Any]:
    """Read MARC21 ISO 2709 bytes, primarily for round-trip checks."""
    _require_pymarc()
    if not isinstance(data, bytes):
        raise TypeError("data must be bytes")
    return list(MARCReader(BytesIO(data), to_unicode=True, force_utf8=True))
