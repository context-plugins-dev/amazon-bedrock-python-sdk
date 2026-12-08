from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.authorizer_type_update_payment_manager_response import AuthorizerTypeUpdatePaymentManagerResponseOrStr
from .enums.status_update_payment_manager_response import StatusUpdatePaymentManagerResponseOrStr
from .workload_identity_details import WorkloadIdentityDetails, WorkloadIdentityDetailsDict


class UpdatePaymentManagerResponse(SdkBaseModel):
    payment_manager_arn: str = Field(alias="paymentManagerArn")
    """The Amazon Resource Name (ARN) of the updated payment manager."""

    payment_manager_id: str = Field(alias="paymentManagerId")
    """The unique identifier of the updated payment manager."""

    name: str
    """The name of the updated payment manager."""

    authorizer_type: AuthorizerTypeUpdatePaymentManagerResponseOrStr = Field(alias="authorizerType")
    """The type of authorizer for the updated payment manager."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role associated with the updated payment manager."""

    workload_identity_details: Optional[WorkloadIdentityDetails] = Field(default=UNSET, alias="workloadIdentityDetails")
    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the payment manager was last updated."""

    status: StatusUpdatePaymentManagerResponseOrStr
    """The current status of the updated payment manager. Possible values include CREATING, READY, UPDATING, DELETING,
    CREATE_FAILED, UPDATE_FAILED, and DELETE_FAILED."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt sensitive payment manager data at rest, if
    configured."""


class UpdatePaymentManagerResponseDict(TypedDict):
    payment_manager_arn: str
    payment_manager_id: str
    name: str
    authorizer_type: AuthorizerTypeUpdatePaymentManagerResponseOrStr
    role_arn: str
    workload_identity_details: NotRequired[WorkloadIdentityDetailsDict]
    last_updated_at: RFC3339DateTime
    status: StatusUpdatePaymentManagerResponseOrStr
    kms_key_arn: NotRequired[str]
