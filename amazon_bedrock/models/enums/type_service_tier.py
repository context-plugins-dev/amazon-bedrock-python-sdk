from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeServiceTier(str, Enum):
    """Specifies the processing tier type used for serving the request."""

    PRIORITY = "priority"
    DEFAULT = "default"
    FLEX = "flex"
    RESERVED = "reserved"

    __str__ = str.__str__


TypeServiceTierOrStr: TypeAlias = Annotated[TypeServiceTier | str, open_enum_validator(TypeServiceTier)]
