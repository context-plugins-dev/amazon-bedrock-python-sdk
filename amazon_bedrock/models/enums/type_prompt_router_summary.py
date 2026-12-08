from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypePromptRouterSummary(str, Enum):
    """The summary's type."""

    CUSTOM = "custom"
    DEFAULT = "default"

    __str__ = str.__str__


TypePromptRouterSummaryOrStr: TypeAlias = Annotated[
    TypePromptRouterSummary | str, open_enum_validator(TypePromptRouterSummary)
]
