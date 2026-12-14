from book2marc.validation import _isbn10_is_valid, _isbn13_is_valid


def test_isbn10_checksum() -> None:
    assert _isbn10_is_valid("0-306-40615-2")
    assert not _isbn10_is_valid("0-306-40615-3")


def test_isbn13_checksum() -> None:
    assert _isbn13_is_valid("978-0-306-40615-7")
    assert not _isbn13_is_valid("978-0-306-40615-8")
