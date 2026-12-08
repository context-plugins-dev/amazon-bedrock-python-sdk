from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ListingMode(str, Enum):
    """The listing mode for the MCP server target configuration. MCP resources for default targets are cached at the
    control plane for faster access. MCP resources for dynamic targets will be dynamically retrieved when listing
    tools."""

    DEFAULT = "DEFAULT"
    DYNAMIC = "DYNAMIC"

    __str__ = str.__str__


ListingModeOrStr: TypeAlias = Annotated[ListingMode | str, open_enum_validator(ListingMode)]
