from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_delete_policy_engine_response import StatusDeletePolicyEngineResponseOrStr


class DeletePolicyEngineResponse(SdkBaseModel):
    policy_engine_id: str = Field(alias="policyEngineId")
    """The unique identifier of the policy engine being deleted. This confirms which policy engine the deletion
    operation targets."""

    name: str
    """The customer-assigned name of the deleted policy engine."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the deleted policy engine was originally created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the deleted policy engine was last modified before deletion. This tracks the final state of
    the policy engine before it was removed from the system."""

    policy_engine_arn: str = Field(alias="policyEngineArn")
    """The Amazon Resource Name (ARN) of the deleted policy engine. This globally unique identifier confirms which
    policy engine resource was successfully removed."""

    status: StatusDeletePolicyEngineResponseOrStr
    """The status of the policy engine deletion operation. This provides status about any issues that occurred during
    the deletion process."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the policy engine data."""

    description: Optional[str] = UNSET
    """The human-readable description of the deleted policy engine."""

    status_reasons: list[str] = Field(alias="statusReasons")
    """Additional information about the deletion status. This provides details about the deletion process or any issues
    that may have occurred."""


class DeletePolicyEngineResponseDict(TypedDict):
    policy_engine_id: str
    name: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    policy_engine_arn: str
    status: StatusDeletePolicyEngineResponseOrStr
    encryption_key_arn: NotRequired[str]
    description: NotRequired[str]
    status_reasons: list[str]
