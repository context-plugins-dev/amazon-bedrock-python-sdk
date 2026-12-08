from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_variant_muzncd import StatusVariantMuzncdOrStr


class GetPolicyEngineResponse(SdkBaseModel):
    policy_engine_id: str = Field(alias="policyEngineId")
    """The unique identifier of the retrieved policy engine. This matches the policy engine ID provided in the request
    and serves as the system identifier."""

    name: str
    """The customer-assigned name of the policy engine. This is the human-readable identifier that was specified when
    the policy engine was created."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the policy engine was originally created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the policy engine was last modified. This tracks the most recent changes to the policy engine
    configuration."""

    policy_engine_arn: str = Field(alias="policyEngineArn")
    """The Amazon Resource Name (ARN) of the policy engine. This globally unique identifier can be used for
    cross-service references and IAM policy statements."""

    status: StatusVariantMuzncdOrStr
    """The current status of the policy engine."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the policy engine data."""

    description: Optional[str] = UNSET
    """The human-readable description of the policy engine's purpose and scope. This helps administrators understand the
    policy engine's role in governance."""

    status_reasons: list[str] = Field(alias="statusReasons")
    """Additional information about the policy engine status. This provides details about any failures or the current
    state of the policy engine."""


class GetPolicyEngineResponseDict(TypedDict):
    policy_engine_id: str
    name: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    policy_engine_arn: str
    status: StatusVariantMuzncdOrStr
    encryption_key_arn: NotRequired[str]
    description: NotRequired[str]
    status_reasons: list[str]
