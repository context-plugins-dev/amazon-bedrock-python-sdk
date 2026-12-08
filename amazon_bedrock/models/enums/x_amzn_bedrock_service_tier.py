from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmznBedrockServiceTier(str, Enum):
    PRIORITY = "priority"
    DEFAULT = "default"
    FLEX = "flex"
    RESERVED = "reserved"

    __str__ = str.__str__


XAmznBedrockServiceTierOrStr: TypeAlias = Annotated[
    XAmznBedrockServiceTier | str, open_enum_validator(XAmznBedrockServiceTier)
]
