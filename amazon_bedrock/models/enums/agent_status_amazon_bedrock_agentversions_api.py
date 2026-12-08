from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentStatusAmazonBedrockAgentversionsApi(str, Enum):
    """The status of the agent that the version belongs to."""

    CREATING = "CREATING"
    PREPARING = "PREPARING"
    PREPARED = "PREPARED"
    NOT_PREPARED = "NOT_PREPARED"
    DELETING = "DELETING"
    FAILED = "FAILED"
    VERSIONING = "VERSIONING"
    UPDATING = "UPDATING"

    __str__ = str.__str__


AgentStatusAmazonBedrockAgentversionsApiOrStr: TypeAlias = Annotated[
    AgentStatusAmazonBedrockAgentversionsApi | str, open_enum_validator(AgentStatusAmazonBedrockAgentversionsApi)
]
