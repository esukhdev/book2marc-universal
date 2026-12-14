from book2marc import (
    validate_bibliographic_record,
    validate_item,
    validate_library_profile,
)

RECORD = {
    "schema_version": "0.1.0",
    "record_id": "rec-001",
    "record_status": "provisional",
    "title": {"main_title": "Cataloguing with Book2MARC"},
    "identifiers": [{"scheme": "isbn_13", "value": "9780306406157"}],
    "provenance": [{
        "source": "Test fixture",
        "source_type": "user_input",
        "method": "manual_entry",
        "verification": "unverified",
        "confidence": 0.8
    }],
    "created_at": "2026-12-14T10:00:00Z",
    "updated_at": "2026-12-14T10:00:00Z"
}


def test_valid_bibliographic_record_passes() -> None:
    report = validate_bibliographic_record(RECORD)
    assert report.is_valid
    assert report.issues == ()


def test_invalid_isbn_checksum_is_reported() -> None:
    record = {**RECORD, "identifiers": [{"scheme": "isbn_13", "value": "9780306406158"}]}
    report = validate_bibliographic_record(record)
    assert not report.is_valid
    assert any(issue.code == "invalid_isbn13_checksum" for issue in report.issues)


def test_ai_generated_metadata_cannot_be_approved_without_librarian_verification() -> None:
    record = {
        **RECORD,
        "record_status": "approved",
        "provenance": [{
            "source": "AI assistant",
            "source_type": "ai_generated",
            "method": "language_model",
            "verification": "unverified"
        }]
    }
    report = validate_bibliographic_record(record)
    assert not report.is_valid
    assert any(issue.code == "ai_metadata_requires_review" for issue in report.issues)


def test_valid_item_passes() -> None:
    item = {
        "schema_version": "0.1.0",
        "item_id": "item-001",
        "manifestation_id": "man-001",
        "item_status": "provisional",
        "barcode": None,
        "branch_code": None
    }
    assert validate_item(item).is_valid


def test_valid_library_profile_passes() -> None:
    profile = {
        "schema_version": "0.1.0",
        "profile_id": "default",
        "name": "Default library profile",
        "standards": {
            "bibliographic_format": "MARC21",
            "cataloguing_code": "RDA",
            "classification_scheme": "DDC",
            "classification_edition": "23",
            "subject_heading_scheme": "LCSH",
            "cutter_table": "Cutter-Sanborn Three-Figure"
        },
        "local_rules": {
            "branch_codes": [],
            "item_types": [],
            "shelving_locations": []
        }
    }
    assert validate_library_profile(profile).is_valid


def test_unknown_schema_name_raises_value_error() -> None:
    from book2marc.validation import load_schema

    try:
        load_schema("unknown")
    except ValueError as exc:
        assert "Unknown schema name" in str(exc)
    else:
        raise AssertionError("Expected ValueError")
