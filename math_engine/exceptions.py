"""Custom exceptions for the Euclid Elements mathematical framework."""


class MathEngineError(Exception):
    """Base exception for all mathematical and validation errors."""


class InvalidInputError(MathEngineError):
    """Raised when input coordinates, scalars, or parameters fail validation."""


class DegenerateGeometryError(MathEngineError):
    """Raised when geometric primitives cannot form a valid intersection or figure."""