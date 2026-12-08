from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorizer_configuration import AuthorizerConfiguration, AuthorizerConfigurationDict
from .enums.authorizer_type_payments_managers_request_update_payment_manager import (
    AuthorizerTypePaymentsManagersRequestUpdatePaymentManagerOrStr,
)


class PaymentsManagersRequestUpdatePaymentManager(SdkBaseModel):
    description: Optional[str] = UNSET
    """The updated description of the payment manager."""

    authorizer_type: Optional[AuthorizerTypePaymentsManagersRequestUpdatePaymentManagerOrStr] = Field(
        default=UNSET, alias="authorizerType"
    )
    """The updated authorizer type for the payment manager."""

    authorizer_configuration: Optional[AuthorizerConfiguration] = Field(default=UNSET, alias="authorizerConfiguration")
    """Exactly one member is set."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The updated Amazon Resource Name (ARN) of the IAM role for the payment manager."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The updated Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt sensitive payment manager
    data at rest."""


class PaymentsManagersRequestUpdatePaymentManagerDict(TypedDict):
    description: NotRequired[str]
    authorizer_type: NotRequired[AuthorizerTypePaymentsManagersRequestUpdatePaymentManagerOrStr]
    authorizer_configuration: NotRequired[AuthorizerConfigurationDict]
    role_arn: NotRequired[str]
    client_token: NotRequired[str]
    kms_key_arn: NotRequired[str]
