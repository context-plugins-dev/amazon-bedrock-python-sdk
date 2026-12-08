from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServerDefinition(SdkBaseModel):
    schema_version: Optional[str] = Field(default=UNSET, alias="schemaVersion")
    """The schema version of the MCP server configuration. The schema version identifies the format of the server
    definition content."""

    inline_content: Optional[str] = Field(default=UNSET, alias="inlineContent")
    """The inline content of the server definition."""


class ServerDefinitionDict(TypedDict):
    schema_version: NotRequired[str]
    inline_content: NotRequired[str]
