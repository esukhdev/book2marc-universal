from book2marc import (
    create_bibliographic_record,
    create_item,
    create_library_profile,
    validate_bibliographic_record,
    validate_item,
    validate_library_profile,
)


def test_factory_record_is_valid_and_starts_as_draft() -> None:
    record = create_bibliographic_record("  Introduction to Library Science  ")
    assert record["record_status"] == "draft"
    assert record["title"]["main_title"] == "Introduction to Library Science"
    assert validate_bibliographic_record(record).is_valid


def test_factory_item_is_valid_and_does_not_invent_local_values() -> None:
    item = create_item("manifestation-123")
    assert item["barcode"] is None
    assert item["branch_code"] is None
    assert item["item_type"] is None
    assert validate_item(item).is_valid


def test_factory_profile_uses_configurable_project_defaults() -> None:
    profile = create_library_profile("default", "Default Library")
    assert profile["standards"]["bibliographic_format"] == "MARC21"
    assert profile["standards"]["classification_scheme"] == "DDC"
    assert validate_library_profile(profile).is_valid


def test_factory_rejects_empty_title() -> None:
    try:
        create_bibliographic_record("  ")
    except ValueError as exc:
        assert "main_title" in str(exc)
    else:
        raise AssertionError("Expected ValueError")


def test_factory_cannot_create_approved_record_without_review() -> None:
    try:
        create_bibliographic_record("A title", record_status="approved")
    except ValueError as exc:
        assert "New records must start" in str(exc)
    else:
        raise AssertionError("Expected ValueError")
