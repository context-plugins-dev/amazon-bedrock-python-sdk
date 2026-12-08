from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_variant_muzncd import StatusVariantMuzncdOrStr


class PolicyEngine(SdkBaseModel):
    policy_engine_id: str = Field(alias="policyEngineId")
    """The unique identifier for the policy engine. This system-generated identifier consists of the user name plus a
    10-character generated suffix and serves as the primary key for policy engine operations."""

    name: str
    """The customer-assigned immutable name for the policy engine. This human-readable identifier must be unique within
    the account and cannot exceed 48 characters."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the policy engine was originally created. This is automatically set by the service and used
    for auditing and lifecycle management."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the policy engine was last modified. This tracks the most recent changes to the policy engine
    configuration or metadata."""

    policy_engine_arn: str = Field(alias="policyEngineArn")
    """The Amazon Resource Name (ARN) of the policy engine. This globally unique identifier can be used for
    cross-service references and IAM policy statements."""

    status: StatusVariantMuzncdOrStr
    """The current status of the policy engine."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the policy engine data."""

    description: Optional[str] = UNSET
    """A human-readable description of the policy engine's purpose and scope. Limited to 4,096 characters, this helps
    administrators understand the policy engine's role in the overall governance strategy."""

    status_reasons: list[str] = Field(alias="statusReasons")
    """Additional information about the policy engine status. This provides details about any failures or the current
    state of the policy engine lifecycle."""


class PolicyEngineDict(TypedDict):
    policy_engine_id: str
    name: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    policy_engine_arn: str
    status: StatusVariantMuzncdOrStr
    encryption_key_arn: NotRequired[str]
    description: NotRequired[str]
    status_reasons: list[str]
