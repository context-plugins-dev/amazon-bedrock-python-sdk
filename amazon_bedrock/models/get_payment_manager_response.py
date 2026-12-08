from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .authorizer_configuration import AuthorizerConfiguration, AuthorizerConfigurationDict
from .enums.authorizer_type_variant_xpcycl import AuthorizerTypeVariantXpcyclOrStr
from .enums.status_creating import StatusCreatingOrStr
from .workload_identity_details import WorkloadIdentityDetails, WorkloadIdentityDetailsDict


class GetPaymentManagerResponse(SdkBaseModel):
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

    authorizer_configuration: Optional[AuthorizerConfiguration] = Field(default=UNSET, alias="authorizerConfiguration")
    """Exactly one member is set."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role associated with the payment manager."""

    workload_identity_details: Optional[WorkloadIdentityDetails] = Field(default=UNSET, alias="workloadIdentityDetails")
    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the payment manager was created."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the payment manager was last updated."""

    status: StatusCreatingOrStr
    """The current status of the payment manager. Possible values include CREATING, READY, UPDATING, DELETING,
    CREATE_FAILED, UPDATE_FAILED, and DELETE_FAILED."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags associated with the payment manager."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt sensitive payment manager data at rest, if
    configured."""


class GetPaymentManagerResponseDict(TypedDict):
    payment_manager_arn: str
    payment_manager_id: str
    name: str
    description: NotRequired[str]
    authorizer_type: AuthorizerTypeVariantXpcyclOrStr
    authorizer_configuration: NotRequired[AuthorizerConfigurationDict]
    role_arn: str
    workload_identity_details: NotRequired[WorkloadIdentityDetailsDict]
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
    status: StatusCreatingOrStr
    tags: NotRequired[dict[str, str]]
    kms_key_arn: NotRequired[str]
