from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteAgentRuntimeEndpointResponse(str, Enum):
    """The current status of the AgentCore Runtime endpoint deletion."""

    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    READY = "READY"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusDeleteAgentRuntimeEndpointResponseOrStr: TypeAlias = Annotated[
    StatusDeleteAgentRuntimeEndpointResponse | str, open_enum_validator(StatusDeleteAgentRuntimeEndpointResponse)
]
