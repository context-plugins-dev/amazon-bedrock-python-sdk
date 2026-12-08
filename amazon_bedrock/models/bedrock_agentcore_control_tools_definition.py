from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreControlToolsDefinition(SdkBaseModel):
    protocol_version: Optional[str] = Field(default=UNSET, alias="protocolVersion")
    """The protocol version of the tools definition based on the MCP protocol specification. If not specified, the
    version is auto-detected from the content."""

    inline_content: Optional[str] = Field(default=UNSET, alias="inlineContent")
    """The JSON content containing the MCP tools definition, conforming to the MCP protocol specification."""


class BedrockAgentcoreControlToolsDefinitionDict(TypedDict):
    protocol_version: NotRequired[str]
    inline_content: NotRequired[str]
