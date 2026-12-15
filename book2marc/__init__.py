"""Book2MARC shared cataloguing engine."""

__version__ = "0.2.0"

from .factories import create_bibliographic_record, create_item, create_library_profile
from .marc21 import (
    bibliographic_record_to_marc,
    export_mrc,
    export_mrk,
    read_mrc,
    validate_marc_record,
)
from .validation import (
    ValidationIssue,
    ValidationReport,
    validate_bibliographic_record,
    validate_item,
    validate_library_profile,
)

__all__ = [
    "ValidationIssue", "ValidationReport", "__version__",
    "bibliographic_record_to_marc", "create_bibliographic_record", "create_item",
    "create_library_profile", "export_mrc", "export_mrk", "read_mrc",
    "validate_bibliographic_record", "validate_item", "validate_library_profile",
    "validate_marc_record",
]
