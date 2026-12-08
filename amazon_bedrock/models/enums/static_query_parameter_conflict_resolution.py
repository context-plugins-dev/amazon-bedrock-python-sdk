from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StaticQueryParameterConflictResolution(str, Enum):
    """Controls precedence when a client request supplies a query parameter whose name matches a configured static query
    parameter. If not set, defaults to CLIENT_OVERRIDE: CLIENT_OVERRIDE - The client-supplied value overrides the
    configured static value for that parameter name. STATIC_OVERRIDE - The configured static value is retained,
    overriding the client-supplied value for that parameter name."""

    CLIENT_OVERRIDE = "CLIENT_OVERRIDE"
    STATIC_OVERRIDE = "STATIC_OVERRIDE"

    __str__ = str.__str__


StaticQueryParameterConflictResolutionOrStr: TypeAlias = Annotated[
    StaticQueryParameterConflictResolution | str, open_enum_validator(StaticQueryParameterConflictResolution)
]
