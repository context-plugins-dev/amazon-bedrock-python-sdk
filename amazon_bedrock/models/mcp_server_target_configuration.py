from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.listing_mode import ListingModeOrStr
from .mcp_tool_schema_configuration import McpToolSchemaConfiguration, McpToolSchemaConfigurationDict


class McpServerTargetConfiguration(SdkBaseModel):
    endpoint: str
    """The endpoint for the MCP server target configuration."""

    mcp_tool_schema: Optional[McpToolSchemaConfiguration] = Field(default=UNSET, alias="mcpToolSchema")
    """Exactly one member is set."""

    listing_mode: Optional[ListingModeOrStr] = Field(default=UNSET, alias="listingMode")
    """The listing mode for the MCP server target configuration. MCP resources for default targets are cached at the
    control plane for faster access. MCP resources for dynamic targets will be dynamically retrieved when listing
    tools."""

    resource_priority: Optional[int] = Field(default=UNSET, alias="resourcePriority")
    """Priority for resolving MCP server targets with shared resource URIs. Lower values take precedence. Defaults to
    1000 when not set."""


class McpServerTargetConfigurationDict(TypedDict):
    endpoint: str
    mcp_tool_schema: NotRequired[McpToolSchemaConfigurationDict]
    listing_mode: NotRequired[ListingModeOrStr]
    resource_priority: NotRequired[int]
