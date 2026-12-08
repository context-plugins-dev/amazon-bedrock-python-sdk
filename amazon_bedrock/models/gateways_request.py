from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorizer_configuration import AuthorizerConfiguration, AuthorizerConfigurationDict
from .domain_override import DomainOverride, DomainOverrideDict
from .enums.authorizer_type_gateways_request import AuthorizerTypeGatewaysRequestOrStr
from .enums.exception_level import ExceptionLevelOrStr
from .enums.protocol_type_gateways_request_variant_glsbuq import ProtocolTypeGatewaysRequestVariantGlsbuqOrStr
from .gateway_interceptor_configuration import GatewayInterceptorConfiguration, GatewayInterceptorConfigurationDict
from .gateway_policy_engine_configuration import GatewayPolicyEngineConfiguration, GatewayPolicyEngineConfigurationDict
from .gateway_protocol_configuration import GatewayProtocolConfiguration, GatewayProtocolConfigurationDict


class GatewaysRequest(SdkBaseModel):
    name: str
    """The name of the gateway. The name must be unique within your account."""

    description: Optional[str] = UNSET
    """The description of the gateway."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role that provides permissions for the gateway to access Amazon Web
    Services services."""

    protocol_type: Optional[ProtocolTypeGatewaysRequestVariantGlsbuqOrStr] = Field(default=UNSET, alias="protocolType")
    """The protocol type for the gateway."""

    protocol_configuration: Optional[GatewayProtocolConfiguration] = Field(default=UNSET, alias="protocolConfiguration")
    """Exactly one member is set."""

    authorizer_type: AuthorizerTypeGatewaysRequestOrStr = Field(alias="authorizerType")
    """The type of authorizer to use for the gateway. CUSTOM_JWT - Authorize with a bearer token. AWS_IAM - Authorize
    with your Amazon Web Services IAM credentials. NONE - No authorization"""

    authorizer_configuration: Optional[AuthorizerConfiguration] = Field(default=UNSET, alias="authorizerConfiguration")
    """Exactly one member is set."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt data associated with the gateway."""

    interceptor_configurations: Optional[list[GatewayInterceptorConfiguration]] = Field(
        default=UNSET, alias="interceptorConfigurations"
    )
    """A list of configuration settings for a gateway interceptor. Gateway interceptors allow custom code to be invoked
    during gateway invocations."""

    policy_engine_configuration: Optional[GatewayPolicyEngineConfiguration] = Field(
        default=UNSET, alias="policyEngineConfiguration"
    )
    exception_level: Optional[ExceptionLevelOrStr] = Field(default=UNSET, alias="exceptionLevel")
    """The level of detail in error messages returned when invoking the gateway. If the value is DEBUG, granular
    exception messages are returned to help a user debug the gateway. If the value is omitted, a generic error message
    is returned to the end user."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs to associate with the gateway as metadata tags."""

    domain_override: Optional[DomainOverride] = Field(default=UNSET, alias="domainOverride")


class GatewaysRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    client_token: NotRequired[str]
    role_arn: str
    protocol_type: NotRequired[ProtocolTypeGatewaysRequestVariantGlsbuqOrStr]
    protocol_configuration: NotRequired[GatewayProtocolConfigurationDict]
    authorizer_type: AuthorizerTypeGatewaysRequestOrStr
    authorizer_configuration: NotRequired[AuthorizerConfigurationDict]
    kms_key_arn: NotRequired[str]
    interceptor_configurations: NotRequired[list[GatewayInterceptorConfigurationDict]]
    policy_engine_configuration: NotRequired[GatewayPolicyEngineConfigurationDict]
    exception_level: NotRequired[ExceptionLevelOrStr]
    tags: NotRequired[dict[str, str]]
    domain_override: NotRequired[DomainOverrideDict]
