from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InboundTokenClaimValueType(str, Enum):
    """The data type of the claim value to check for. Use STRING if you want to find an exact match to a string you
    define. Use STRING_ARRAY if you want to fnd a match to at least one value in an array you define."""

    STRING = "STRING"
    STRING_ARRAY = "STRING_ARRAY"

    __str__ = str.__str__


InboundTokenClaimValueTypeOrStr: TypeAlias = Annotated[
    InboundTokenClaimValueType | str, open_enum_validator(InboundTokenClaimValueType)
]
