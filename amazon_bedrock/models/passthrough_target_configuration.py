from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_type_amazon_bedrock_operations_api import ProtocolTypeAmazonBedrockOperationsApiOrStr
from .enums.static_query_parameter_conflict_resolution import StaticQueryParameterConflictResolutionOrStr
from .http_api_schema_configuration import HttpApiSchemaConfiguration, HttpApiSchemaConfigurationDict
from .stickiness_configuration import StickinessConfiguration, StickinessConfigurationDict


class PassthroughTargetConfiguration(SdkBaseModel):
    endpoint: str
    """The HTTPS endpoint that the gateway forwards requests to for this passthrough target."""

    protocol_type: ProtocolTypeAmazonBedrockOperationsApiOrStr = Field(alias="protocolType")
    """The application protocol that the passthrough target implements. This value is required for passthrough targets:
    MCP - The Model Context Protocol. A2A - The Agent-to-Agent protocol. INFERENCE - The protocol for routing requests
    to a large language model (LLM) provider. CUSTOM - A custom application protocol."""

    schema_value: Optional[HttpApiSchemaConfiguration] = Field(default=UNSET, alias="schema")
    stickiness_configuration: Optional[StickinessConfiguration] = Field(default=UNSET, alias="stickinessConfiguration")
    static_query_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="staticQueryParameters")
    """A map of static query parameters that the gateway always appends to the outbound URL when forwarding requests to
    the target. The total outbound URL length, which includes the endpoint and the percent-encoded query parameters, is
    enforced by the service."""

    static_query_parameter_conflict_resolution: Optional[StaticQueryParameterConflictResolutionOrStr] = Field(
        default=UNSET, alias="staticQueryParameterConflictResolution"
    )
    """Controls precedence when a client request supplies a query parameter whose name matches a configured static query
    parameter. If not set, defaults to CLIENT_OVERRIDE: CLIENT_OVERRIDE - The client-supplied value overrides the
    configured static value for that parameter name. STATIC_OVERRIDE - The configured static value is retained,
    overriding the client-supplied value for that parameter name."""


class PassthroughTargetConfigurationDict(TypedDict):
    endpoint: str
    protocol_type: ProtocolTypeAmazonBedrockOperationsApiOrStr
    schema_value: NotRequired[HttpApiSchemaConfigurationDict]
    stickiness_configuration: NotRequired[StickinessConfigurationDict]
    static_query_parameters: NotRequired[dict[str, str]]
    static_query_parameter_conflict_resolution: NotRequired[StaticQueryParameterConflictResolutionOrStr]
