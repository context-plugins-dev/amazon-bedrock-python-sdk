from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .authorizer_configuration import AuthorizerConfiguration, AuthorizerConfigurationDict
from .enums.authorizer_type_amazon_bedrock_payments_api import AuthorizerTypeAmazonBedrockPaymentsApiOrStr
from .enums.status_creating import StatusCreatingOrStr
from .workload_identity_details import WorkloadIdentityDetails, WorkloadIdentityDetailsDict


class CreatePaymentManagerResponse(SdkBaseModel):
    payment_manager_arn: str = Field(alias="paymentManagerArn")
    """The Amazon Resource Name (ARN) of the created payment manager."""

    payment_manager_id: str = Field(alias="paymentManagerId")
    """The unique identifier of the created payment manager."""

    name: str
    """The name of the created payment manager."""

    authorizer_type: AuthorizerTypeAmazonBedrockPaymentsApiOrStr = Field(alias="authorizerType")
    """The type of authorizer for the created payment manager."""

    authorizer_configuration: Optional[AuthorizerConfiguration] = Field(default=UNSET, alias="authorizerConfiguration")
    """Exactly one member is set."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role associated with the created payment manager."""

    workload_identity_details: Optional[WorkloadIdentityDetails] = Field(default=UNSET, alias="workloadIdentityDetails")
    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the payment manager was created."""

    status: StatusCreatingOrStr
    """The current status of the payment manager. Possible values include CREATING, READY, UPDATING, DELETING,
    CREATE_FAILED, UPDATE_FAILED, and DELETE_FAILED."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags associated with the created payment manager."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt sensitive payment manager data at rest, if
    configured."""


class CreatePaymentManagerResponseDict(TypedDict):
    payment_manager_arn: str
    payment_manager_id: str
    name: str
    authorizer_type: AuthorizerTypeAmazonBedrockPaymentsApiOrStr
    authorizer_configuration: NotRequired[AuthorizerConfigurationDict]
    role_arn: str
    workload_identity_details: NotRequired[WorkloadIdentityDetailsDict]
    created_at: RFC3339DateTime
    status: StatusCreatingOrStr
    tags: NotRequired[dict[str, str]]
    kms_key_arn: NotRequired[str]
