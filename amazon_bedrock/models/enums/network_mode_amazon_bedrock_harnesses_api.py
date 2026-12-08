from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkModeAmazonBedrockHarnessesApi(str, Enum):
    """The network mode for the AgentCore Runtime."""

    PUBLIC = "PUBLIC"
    VPC = "VPC"

    __str__ = str.__str__


NetworkModeAmazonBedrockHarnessesApiOrStr: TypeAlias = Annotated[
    NetworkModeAmazonBedrockHarnessesApi | str, open_enum_validator(NetworkModeAmazonBedrockHarnessesApi)
]
