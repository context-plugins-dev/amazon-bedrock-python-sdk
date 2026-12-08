from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreControlServerDefinition(SdkBaseModel):
    schema_version: Optional[str] = Field(default=UNSET, alias="schemaVersion")
    """The schema version of the server definition based on the MCP protocol specification. If not specified, the
    version is auto-detected from the content."""

    inline_content: Optional[str] = Field(default=UNSET, alias="inlineContent")
    """The JSON content containing the MCP server definition, conforming to the MCP protocol specification."""


class BedrockAgentcoreControlServerDefinitionDict(TypedDict):
    schema_version: NotRequired[str]
    inline_content: NotRequired[str]
