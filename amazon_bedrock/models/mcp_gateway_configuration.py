from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.search_type import SearchTypeOrStr
from .session_configuration import SessionConfiguration, SessionConfigurationDict
from .streaming_configuration import StreamingConfiguration, StreamingConfigurationDict


class McpGatewayConfiguration(SdkBaseModel):
    supported_versions: Optional[list[str]] = Field(default=UNSET, alias="supportedVersions")
    """The supported versions of the Model Context Protocol. This field specifies which versions of the protocol the
    gateway can use."""

    instructions: Optional[str] = UNSET
    """The instructions for using the Model Context Protocol gateway. These instructions provide guidance on how to
    interact with the gateway."""

    search_type: Optional[SearchTypeOrStr] = Field(default=UNSET, alias="searchType")
    """The search type for the Model Context Protocol gateway. This field specifies how the gateway handles search
    operations."""

    session_configuration: Optional[SessionConfiguration] = Field(default=UNSET, alias="sessionConfiguration")
    streaming_configuration: Optional[StreamingConfiguration] = Field(default=UNSET, alias="streamingConfiguration")
    disable_mcp_list_tools_pagination: Optional[bool] = Field(default=UNSET, alias="disableMcpListToolsPagination")
    """Specifies whether the gateway disables pagination for the Model Context Protocol (MCP) tools/list operation. When
    set to true, the gateway returns the complete list of tools in a single response without a pagination cursor. When
    set to false or omitted, the gateway returns tools in paginated responses. For information about changing this value
    on an existing gateway, see UpdateGateway."""


class McpGatewayConfigurationDict(TypedDict):
    supported_versions: NotRequired[list[str]]
    instructions: NotRequired[str]
    search_type: NotRequired[SearchTypeOrStr]
    session_configuration: NotRequired[SessionConfigurationDict]
    streaming_configuration: NotRequired[StreamingConfigurationDict]
    disable_mcp_list_tools_pagination: NotRequired[bool]
