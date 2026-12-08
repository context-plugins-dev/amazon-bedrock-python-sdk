from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_gateway_target_configuration import ApiGatewayTargetConfiguration, ApiGatewayTargetConfigurationDict
from .api_schema_configuration import ApiSchemaConfiguration, ApiSchemaConfigurationDict
from .connector_target_configuration import ConnectorTargetConfiguration, ConnectorTargetConfigurationDict
from .mcp_lambda_target_configuration import McpLambdaTargetConfiguration, McpLambdaTargetConfigurationDict
from .mcp_server_target_configuration import McpServerTargetConfiguration, McpServerTargetConfigurationDict


class McpTargetConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    open_api_schema: Optional[ApiSchemaConfiguration] = Field(default=UNSET, alias="openApiSchema")
    """Exactly one member is set."""

    smithy_model: Optional[ApiSchemaConfiguration] = Field(default=UNSET, alias="smithyModel")
    """Exactly one member is set."""

    lambda_: Optional[McpLambdaTargetConfiguration] = Field(default=UNSET, alias="lambda")
    mcp_server: Optional[McpServerTargetConfiguration] = Field(default=UNSET, alias="mcpServer")
    api_gateway: Optional[ApiGatewayTargetConfiguration] = Field(default=UNSET, alias="apiGateway")
    connector: Optional[ConnectorTargetConfiguration] = UNSET


class McpTargetConfigurationDict(TypedDict):
    open_api_schema: NotRequired[ApiSchemaConfigurationDict]
    smithy_model: NotRequired[ApiSchemaConfigurationDict]
    lambda_: NotRequired[McpLambdaTargetConfigurationDict]
    mcp_server: NotRequired[McpServerTargetConfigurationDict]
    api_gateway: NotRequired[ApiGatewayTargetConfigurationDict]
    connector: NotRequired[ConnectorTargetConfigurationDict]
