from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrchestrationTypeAgentsRequest(str, Enum):
    """Specifies the type of orchestration strategy for the agent. This is set to DEFAULT orchestration type, by
    default."""

    DEFAULT = "DEFAULT"
    CUSTOM_ORCHESTRATION = "CUSTOM_ORCHESTRATION"

    __str__ = str.__str__


OrchestrationTypeAgentsRequestOrStr: TypeAlias = Annotated[
    OrchestrationTypeAgentsRequest | str, open_enum_validator(OrchestrationTypeAgentsRequest)
]
