from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProjectStageDataAutomationProjectsRequest(str, Enum):
    """Optional field to delete a specific DataAutomationProject stage"""

    DEVELOPMENT = "DEVELOPMENT"
    LIVE = "LIVE"

    __str__ = str.__str__


ProjectStageDataAutomationProjectsRequestOrStr: TypeAlias = Annotated[
    ProjectStageDataAutomationProjectsRequest | str, open_enum_validator(ProjectStageDataAutomationProjectsRequest)
]
