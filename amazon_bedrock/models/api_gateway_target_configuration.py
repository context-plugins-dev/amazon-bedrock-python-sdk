from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .api_gateway_tool_configuration import ApiGatewayToolConfiguration, ApiGatewayToolConfigurationDict


class ApiGatewayTargetConfiguration(SdkBaseModel):
    rest_api_id: str = Field(alias="restApiId")
    """The ID of the API Gateway REST API."""

    stage: str
    """The ID of the stage of the REST API to add as a target."""

    api_gateway_tool_configuration: ApiGatewayToolConfiguration = Field(alias="apiGatewayToolConfiguration")


class ApiGatewayTargetConfigurationDict(TypedDict):
    rest_api_id: str
    stage: str
    api_gateway_tool_configuration: ApiGatewayToolConfigurationDict
