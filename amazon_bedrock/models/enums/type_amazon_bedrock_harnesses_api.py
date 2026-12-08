from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockHarnessesApi(str, Enum):
    """The type of tool."""

    REMOTE_MCP = "remote_mcp"
    AGENTCORE_BROWSER = "agentcore_browser"
    AGENTCORE_GATEWAY = "agentcore_gateway"
    INLINE_FUNCTION = "inline_function"
    AGENTCORE_CODE_INTERPRETER = "agentcore_code_interpreter"

    __str__ = str.__str__


TypeAmazonBedrockHarnessesApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockHarnessesApi | str, open_enum_validator(TypeAmazonBedrockHarnessesApi)
]
