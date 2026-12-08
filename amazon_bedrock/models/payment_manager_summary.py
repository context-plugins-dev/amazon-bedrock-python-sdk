from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.authorizer_type_variant_xpcycl import AuthorizerTypeVariantXpcyclOrStr
from .enums.status_creating import StatusCreatingOrStr


class PaymentManagerSummary(SdkBaseModel):
    payment_manager_arn: str = Field(alias="paymentManagerArn")
    """The Amazon Resource Name (ARN) of the payment manager."""

    payment_manager_id: str = Field(alias="paymentManagerId")
    """The unique identifier of the payment manager."""

    name: str
    """The name of the payment manager."""

    description: Optional[str] = UNSET
    """The description of the payment manager."""

    authorizer_type: AuthorizerTypeVariantXpcyclOrStr = Field(alias="authorizerType")
    """The type of authorizer used by the payment manager. CUSTOM_JWT - Authorize with a bearer token. AWS_IAM -
    Authorize with your Amazon Web Services IAM credentials."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role associated with the payment manager."""

    status: StatusCreatingOrStr
    """The current status of the payment manager. Possible values include CREATING, READY, UPDATING, DELETING,
    CREATE_FAILED, UPDATE_FAILED, and DELETE_FAILED."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the payment manager was created."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the payment manager was last updated."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt sensitive payment manager data at rest, if
    configured."""


class PaymentManagerSummaryDict(TypedDict):
    payment_manager_arn: str
    payment_manager_id: str
    name: str
    description: NotRequired[str]
    authorizer_type: AuthorizerTypeVariantXpcyclOrStr
    role_arn: str
    status: StatusCreatingOrStr
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: RFC3339DateTime
    kms_key_arn: NotRequired[str]
