"""
errors          OWNER: Member 3          BUILD ROUND: 0 (ALREADY DONE, do not change)

WHAT IT IS:
    Three error types the whole group uses, so every class complains in the same way.

WHEN TO USE WHICH:
    ValidationError         a value is empty, negative, zero (when it must be more than 0) or the wrong type
    IllegalStateError       the action is not allowed now (submit an empty order, check an arrival twice, ...)
    InsufficientStockError  asking for more stock than we have

HOW TO USE IT:
    from shared.errors import ValidationError
    raise ValidationError("name cannot be empty")
"""


class ValidationError(ValueError):
    """A value is empty, negative or otherwise invalid."""


class IllegalStateError(Exception):
    """The action is not allowed in the current state."""


class InsufficientStockError(Exception):
    """More stock was asked for than is available."""
