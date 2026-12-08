from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetTypeAmazonBedrockTargetsApi(str, Enum):
    """The type of the target."""

    OPEN_API_SCHEMA = "OPEN_API_SCHEMA"
    SMITHY_MODEL = "SMITHY_MODEL"
    MCP_SERVER = "MCP_SERVER"
    LAMBDA = "LAMBDA"
    API_GATEWAY = "API_GATEWAY"
    CONNECTOR = "CONNECTOR"
    AGENTCORE_RUNTIME = "AGENTCORE_RUNTIME"
    PASSTHROUGH = "PASSTHROUGH"
    PROVIDER = "PROVIDER"
    HTTP_CONNECTOR = "HTTP_CONNECTOR"

    __str__ = str.__str__


TargetTypeAmazonBedrockTargetsApiOrStr: TypeAlias = Annotated[
    TargetTypeAmazonBedrockTargetsApi | str, open_enum_validator(TargetTypeAmazonBedrockTargetsApi)
]
