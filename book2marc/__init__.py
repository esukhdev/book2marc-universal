"""Book2MARC shared cataloguing engine, initial core release."""

__version__ = "0.1.0"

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
    "validate_bibliographic_record",
    "validate_item",
    "validate_library_profile",
]
