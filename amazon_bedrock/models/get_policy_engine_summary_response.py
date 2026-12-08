from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_active import StatusActiveOrStr


class GetPolicyEngineSummaryResponse(SdkBaseModel):
    policy_engine_id: str = Field(alias="policyEngineId")
    """The unique identifier of the policy engine."""

    name: str
    """The customer-assigned name of the policy engine."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the policy engine was originally created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the policy engine was last modified."""

    policy_engine_arn: str = Field(alias="policyEngineArn")
    """The Amazon Resource Name (ARN) of the policy engine."""

    status: StatusActiveOrStr
    """The current status of the policy engine."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the policy engine data."""


class GetPolicyEngineSummaryResponseDict(TypedDict):
    policy_engine_id: str
    name: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    policy_engine_arn: str
    status: StatusActiveOrStr
    encryption_key_arn: NotRequired[str]
