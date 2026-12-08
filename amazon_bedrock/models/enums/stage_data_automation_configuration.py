from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StageDataAutomationConfiguration(str, Enum):
    """Data automation stage."""

    LIVE = "LIVE"
    DEVELOPMENT = "DEVELOPMENT"

    __str__ = str.__str__


StageDataAutomationConfigurationOrStr: TypeAlias = Annotated[
    StageDataAutomationConfiguration | str, open_enum_validator(StageDataAutomationConfiguration)
]
