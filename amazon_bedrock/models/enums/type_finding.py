from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFinding(str, Enum):
    """The type or category of the finding. This classifies the finding as an error, warning, recommendation, or
    informational message to help users understand the severity and nature of the issue."""

    VALID = "VALID"
    INVALID = "INVALID"
    NOT_TRANSLATABLE = "NOT_TRANSLATABLE"
    ALLOW_ALL = "ALLOW_ALL"
    ALLOW_NONE = "ALLOW_NONE"
    DENY_ALL = "DENY_ALL"
    DENY_NONE = "DENY_NONE"

    __str__ = str.__str__


TypeFindingOrStr: TypeAlias = Annotated[TypeFinding | str, open_enum_validator(TypeFinding)]
