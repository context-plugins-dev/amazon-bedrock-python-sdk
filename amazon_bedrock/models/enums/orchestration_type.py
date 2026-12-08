from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrchestrationType(str, Enum):
    """Specifies the orchestration strategy for the agent."""

    DEFAULT = "DEFAULT"
    CUSTOM_ORCHESTRATION = "CUSTOM_ORCHESTRATION"

    __str__ = str.__str__


OrchestrationTypeOrStr: TypeAlias = Annotated[OrchestrationType | str, open_enum_validator(OrchestrationType)]
