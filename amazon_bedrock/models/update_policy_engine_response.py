from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_update_policy_engine_response import StatusUpdatePolicyEngineResponseOrStr


class UpdatePolicyEngineResponse(SdkBaseModel):
    policy_engine_id: str = Field(alias="policyEngineId")
    """The unique identifier of the updated policy engine."""

    name: str
    """The name of the updated policy engine."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The original creation timestamp of the policy engine."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the policy engine was last updated."""

    policy_engine_arn: str = Field(alias="policyEngineArn")
    """The ARN of the updated policy engine."""

    status: StatusUpdatePolicyEngineResponseOrStr
    """The current status of the updated policy engine."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the policy engine data."""

    description: Optional[str] = UNSET
    """The updated description of the policy engine."""

    status_reasons: list[str] = Field(alias="statusReasons")
    """Additional information about the update status."""


class UpdatePolicyEngineResponseDict(TypedDict):
    policy_engine_id: str
    name: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    policy_engine_arn: str
    status: StatusUpdatePolicyEngineResponseOrStr
    encryption_key_arn: NotRequired[str]
    description: NotRequired[str]
    status_reasons: list[str]
