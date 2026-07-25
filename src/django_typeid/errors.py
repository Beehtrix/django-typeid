class TypeIDError(ValueError):
    """Base error class for the library."""


class MalformedTypeIDError(TypeIDError):
    """Thrown when the provided value is not a well-formed TypeID for the field."""
