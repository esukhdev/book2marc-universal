import pytest

pytest.importorskip("pymarc")

from book2marc.marc21 import (
    bibliographic_record_to_marc,
    export_mrc,
    export_mrk,
    read_mrc,
    validate_marc_record,
)


@pytest.fixture
def canonical_record():
    return {
        "schema_version": "0.1.0",
        "record_id": "rec-100",
        "record_status": "provisional",
        "title": {"main_title": "Library science", "subtitle": "An introduction"},
        "identifiers": [{"scheme": "isbn_13", "value": "9780306406157"}],
        "responsibility_statements": [{"statement": "by A. Author"}],
        "edition_statement": "Second edition",
        "publication": [{"place": "Delhi", "publisher": "Example Press", "date": "2025"}],
        "physical_description": {"extent": "250 pages", "dimensions": "24 cm"},
        "languages": ["eng"],
        "subjects": [{"label": "Libraries", "scheme": "LCSH"}],
        "classifications": [{"scheme": "DDC", "edition": "23", "notation": "020"}],
    }


def test_json_maps_to_marc_fields(canonical_record):
    marc = bibliographic_record_to_marc(canonical_record)
    assert marc["001"].data == "rec-100"
    assert len(marc["008"].data) == 40
    assert marc["020"]["a"] == "9780306406157"
    assert marc["245"]["a"] == "Library science"
    assert marc["245"]["b"] == "An introduction"
    assert marc["250"]["a"] == "Second edition"
    assert marc["264"]["b"] == "Example Press"
    assert marc["082"]["a"] == "020"
    assert marc["650"]["a"] == "Libraries"
    assert validate_marc_record(marc).is_valid


def test_mrc_round_trip_preserves_title(canonical_record):
    data = export_mrc(bibliographic_record_to_marc(canonical_record))
    records = read_mrc(data)
    assert len(records) == 1
    assert records[0]["245"]["a"] == "Library science"


def test_mrk_export_is_readable(canonical_record):
    text = export_mrk(bibliographic_record_to_marc(canonical_record))
    assert text.startswith("=LDR  ")
    assert "=245  00$aLibrary science" in text
    assert text.endswith("\\n")


def test_invalid_leader_is_rejected(canonical_record):
    with pytest.raises(ValueError, match="24 characters"):
        bibliographic_record_to_marc(canonical_record, leader="bad")


def test_local_item_values_are_not_generated(canonical_record):
    marc = bibliographic_record_to_marc(canonical_record)
    assert marc.get_fields("952") == []
