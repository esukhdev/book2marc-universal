"""Book2MARC shared cataloguing engine, initial core release."""

__version__ = "0.1.0"

from .factories import create_bibliographic_record, create_item, create_library_profile
from .validation import (
    ValidationIssue,
    ValidationReport,
    validate_bibliographic_record,
    validate_item,
    validate_library_profile,
)

__all__ = [
    "__version__",
    "ValidationIssue",
    "ValidationReport",
    "create_bibliographic_record",
    "create_item",
    "create_library_profile",
    "validate_bibliographic_record",
    "validate_item",
    "validate_library_profile",
]
