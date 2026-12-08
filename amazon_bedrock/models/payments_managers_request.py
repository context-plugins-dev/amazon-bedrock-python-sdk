from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorizer_configuration import AuthorizerConfiguration, AuthorizerConfigurationDict
from .enums.authorizer_type_payments_managers_request import AuthorizerTypePaymentsManagersRequestOrStr


class PaymentsManagersRequest(SdkBaseModel):
    name: str
    """The name of the payment manager."""

    description: Optional[str] = UNSET
    """A description of the payment manager."""

    authorizer_type: AuthorizerTypePaymentsManagersRequestOrStr = Field(alias="authorizerType")
    """The type of authorizer to use for the payment manager. CUSTOM_JWT - Authorize with a bearer token. AWS_IAM -
    Authorize with your Amazon Web Services IAM credentials."""

    authorizer_configuration: Optional[AuthorizerConfiguration] = Field(default=UNSET, alias="authorizerConfiguration")
    """Exactly one member is set."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role that the payment manager assumes to access resources on your
    behalf."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to assign to the payment manager."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the customer managed KMS key to use for encrypting sensitive payment manager
    data at rest. If you don't specify a key, the data is encrypted with an Amazon Web Services owned key."""


class PaymentsManagersRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    authorizer_type: AuthorizerTypePaymentsManagersRequestOrStr
    authorizer_configuration: NotRequired[AuthorizerConfigurationDict]
    role_arn: str
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    kms_key_arn: NotRequired[str]
