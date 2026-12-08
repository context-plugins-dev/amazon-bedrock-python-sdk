from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolTypeAmazonBedrockOperationsApi(str, Enum):
    """The application protocol that the passthrough target implements. This value is required for passthrough targets:
    MCP - The Model Context Protocol. A2A - The Agent-to-Agent protocol. INFERENCE - The protocol for routing requests
    to a large language model (LLM) provider. CUSTOM - A custom application protocol."""

    MCP = "MCP"
    A2_A = "A2A"
    INFERENCE = "INFERENCE"
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


ProtocolTypeAmazonBedrockOperationsApiOrStr: TypeAlias = Annotated[
    ProtocolTypeAmazonBedrockOperationsApi | str, open_enum_validator(ProtocolTypeAmazonBedrockOperationsApi)
]
