from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .authorizer_configuration import AuthorizerConfiguration, AuthorizerConfigurationDict
from .custom_transform_configuration import CustomTransformConfiguration, CustomTransformConfigurationDict
from .domain_override import DomainOverride, DomainOverrideDict
from .enums.authorizer_type_variant_nfnbwy import AuthorizerTypeVariantNfnbwyOrStr
from .enums.exception_level import ExceptionLevelOrStr
from .enums.protocol_type_variant_bagima import ProtocolTypeVariantBagimaOrStr
from .enums.status_update_gateway_response import StatusUpdateGatewayResponseOrStr
from .gateway_interceptor_configuration import GatewayInterceptorConfiguration, GatewayInterceptorConfigurationDict
from .gateway_policy_engine_configuration import GatewayPolicyEngineConfiguration, GatewayPolicyEngineConfigurationDict
from .gateway_protocol_configuration import GatewayProtocolConfiguration, GatewayProtocolConfigurationDict
from .waf_configuration import WafConfiguration, WafConfigurationDict
from .workload_identity_details import WorkloadIdentityDetails, WorkloadIdentityDetailsDict


class UpdateGatewayResponse(SdkBaseModel):
    gateway_arn: str = Field(alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the updated gateway."""

    gateway_id: str = Field(alias="gatewayId")
    """The unique identifier of the updated gateway."""

    gateway_url: Optional[str] = Field(default=UNSET, alias="gatewayUrl")
    """An endpoint for invoking the updated gateway."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the gateway was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the gateway was last updated."""

    status: StatusUpdateGatewayResponseOrStr
    """The current status of the updated gateway."""

    status_reasons: Optional[list[str]] = Field(default=UNSET, alias="statusReasons")
    """The reasons for the current status of the updated gateway."""

    name: str
    """The name of the gateway."""

    description: Optional[str] = UNSET
    """The updated description of the gateway."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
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
    workload_identity_details: Optional[WorkloadIdentityDetails] = Field(default=UNSET, alias="workloadIdentityDetails")
    exception_level: Optional[ExceptionLevelOrStr] = Field(default=UNSET, alias="exceptionLevel")
    """The level of detail in error messages returned when invoking the gateway. If the value is DEBUG, granular
    exception messages are returned to help a user debug the gateway. If the value is omitted, a generic error message
    is returned to the end user."""

    web_acl_arn: Optional[str] = Field(default=UNSET, alias="webAclArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services WAF web ACL associated with the gateway."""

    waf_configuration: Optional[WafConfiguration] = Field(default=UNSET, alias="wafConfiguration")
    domain_override: Optional[DomainOverride] = Field(default=UNSET, alias="domainOverride")


class UpdateGatewayResponseDict(TypedDict):
    gateway_arn: str
    gateway_id: str
    gateway_url: NotRequired[str]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    status: StatusUpdateGatewayResponseOrStr
    status_reasons: NotRequired[list[str]]
    name: str
    description: NotRequired[str]
    role_arn: NotRequired[str]
    protocol_type: NotRequired[ProtocolTypeVariantBagimaOrStr]
    protocol_configuration: NotRequired[GatewayProtocolConfigurationDict]
    authorizer_type: AuthorizerTypeVariantNfnbwyOrStr
    authorizer_configuration: NotRequired[AuthorizerConfigurationDict]
    kms_key_arn: NotRequired[str]
    custom_transform_configuration: NotRequired[CustomTransformConfigurationDict]
    interceptor_configurations: NotRequired[list[GatewayInterceptorConfigurationDict]]
    policy_engine_configuration: NotRequired[GatewayPolicyEngineConfigurationDict]
    workload_identity_details: NotRequired[WorkloadIdentityDetailsDict]
    exception_level: NotRequired[ExceptionLevelOrStr]
    web_acl_arn: NotRequired[str]
    waf_configuration: NotRequired[WafConfigurationDict]
    domain_override: NotRequired[DomainOverrideDict]
