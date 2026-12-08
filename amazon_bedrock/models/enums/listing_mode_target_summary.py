from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ListingModeTargetSummary(str, Enum):
    """The listing mode for the target. MCP resources for DEFAULT targets are cached at the control plane for faster
    access. MCP resources for DYNAMIC targets are retrieved dynamically when listing tools."""

    DEFAULT = "DEFAULT"
    DYNAMIC = "DYNAMIC"

    __str__ = str.__str__


ListingModeTargetSummaryOrStr: TypeAlias = Annotated[
    ListingModeTargetSummary | str, open_enum_validator(ListingModeTargetSummary)
]
