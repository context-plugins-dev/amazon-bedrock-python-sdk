from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ToolsDefinition(SdkBaseModel):
    protocol_version: Optional[str] = Field(default=UNSET, alias="protocolVersion")
    """The MCP protocol version that the tools conform to. This differs from the schemaVersion field in the server
    definition, which identifies the server configuration schema format."""

    inline_content: Optional[str] = Field(default=UNSET, alias="inlineContent")
    """The inline content of the tools definition."""


class ToolsDefinitionDict(TypedDict):
    protocol_version: NotRequired[str]
    inline_content: NotRequired[str]
