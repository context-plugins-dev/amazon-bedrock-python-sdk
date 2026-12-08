from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorizer_configuration import AuthorizerConfiguration, AuthorizerConfigurationDict
from .custom_transform_configuration import CustomTransformConfiguration, CustomTransformConfigurationDict
from .domain_override import DomainOverride, DomainOverrideDict
from .enums.authorizer_type_variant_nfnbwy import AuthorizerTypeVariantNfnbwyOrStr
from .enums.exception_level import ExceptionLevelOrStr
from .enums.protocol_type_variant_bagima import ProtocolTypeVariantBagimaOrStr
from .gateway_interceptor_configuration import GatewayInterceptorConfiguration, GatewayInterceptorConfigurationDict
from .gateway_policy_engine_configuration import GatewayPolicyEngineConfiguration, GatewayPolicyEngineConfigurationDict
from .gateway_protocol_configuration import GatewayProtocolConfiguration, GatewayProtocolConfigurationDict
from .waf_configuration import WafConfiguration, WafConfigurationDict


class GatewaysRequestUpdateGateway(SdkBaseModel):
    name: str
    """The name of the gateway. This name must be the same as the one when the gateway was created."""

    description: Optional[str] = UNSET
    """The updated description for the gateway."""

    role_arn: str = Field(alias="roleArn")
    """The updated IAM role ARN that provides permissions for the gateway."""

    protocol_type: Optional[ProtocolTypeVariantBagimaOrStr] = Field(default=UNSET, alias="protocolType")
    """The updated protocol type for the gateway."""

    protocol_configuration: Optional[GatewayProtocolConfiguration] = Field(default=UNSET, alias="protocolConfiguration")
    """Exactly one member is set."""

    authorizer_type: AuthorizerTypeVariantNfnbwyOrStr = Field(alias="authorizerType")
    """The updated authorizer type for the gateway."""

    authorizer_configuration: Optional[AuthorizerConfiguration] = Field(default=UNSET, alias="authorizerConfiguration")
    """Exactly one member is set."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The updated ARN of the KMS key used to encrypt the gateway."""

    custom_transform_configuration: Optional[CustomTransformConfiguration] = Field(
        default=UNSET, alias="customTransformConfiguration"
    )
    interceptor_configurations: Optional[list[GatewayInterceptorConfiguration]] = Field(
        default=UNSET, alias="interceptorConfigurations"
    )
    """The updated interceptor configurations for the gateway."""

    policy_engine_configuration: Optional[GatewayPolicyEngineConfiguration] = Field(
        default=UNSET, alias="policyEngineConfiguration"
    )
    exception_level: Optional[ExceptionLevelOrStr] = Field(default=UNSET, alias="exceptionLevel")
    """The level of detail in error messages returned when invoking the gateway. If the value is DEBUG, granular
    exception messages are returned to help a user debug the gateway. If the value is omitted, a generic error message
    is returned to the end user."""

    waf_configuration: Optional[WafConfiguration] = Field(default=UNSET, alias="wafConfiguration")
    domain_override: Optional[DomainOverride] = Field(default=UNSET, alias="domainOverride")


class GatewaysRequestUpdateGatewayDict(TypedDict):
    name: str
    description: NotRequired[str]
    role_arn: str
    protocol_type: NotRequired[ProtocolTypeVariantBagimaOrStr]
    protocol_configuration: NotRequired[GatewayProtocolConfigurationDict]
    authorizer_type: AuthorizerTypeVariantNfnbwyOrStr
    authorizer_configuration: NotRequired[AuthorizerConfigurationDict]
    kms_key_arn: NotRequired[str]
    custom_transform_configuration: NotRequired[CustomTransformConfigurationDict]
    interceptor_configurations: NotRequired[list[GatewayInterceptorConfigurationDict]]
    policy_engine_configuration: NotRequired[GatewayPolicyEngineConfigurationDict]
    exception_level: NotRequired[ExceptionLevelOrStr]
    waf_configuration: NotRequired[WafConfigurationDict]
    domain_override: NotRequired[DomainOverrideDict]
