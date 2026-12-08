from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.enforcement_mode_variant_jagszc import EnforcementModeVariantJagszcOrStr
from .enums.status_variant_bwjuil import StatusVariantBwjuilOrStr
from .policy_definition import PolicyDefinition, PolicyDefinitionDict


class Policy(SdkBaseModel):
    policy_id: str = Field(alias="policyId")
    """The unique identifier for the policy. This system-generated identifier consists of the user name plus a
    10-character generated suffix and serves as the primary key for policy operations."""

    name: str
    """The customer-assigned immutable name for the policy. This human-readable identifier must be unique within the
    account and cannot exceed 48 characters."""

    policy_engine_id: str = Field(alias="policyEngineId")
    """The identifier of the policy engine that manages this policy. This establishes the policy engine context for
    policy evaluation and management."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the policy was originally created. This is automatically set by the service and used for
    auditing and lifecycle management."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the policy was last modified. This tracks the most recent changes to the policy configuration
    or metadata."""

    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the policy. This globally unique identifier can be used for cross-service
    references and IAM policy statements."""

    status: StatusVariantBwjuilOrStr
    """The current status of the policy."""

    enforcement_mode: Optional[EnforcementModeVariantJagszcOrStr] = Field(default=UNSET, alias="enforcementMode")
    """The current enforcement mode of the policy."""

    definition: PolicyDefinition
    """Exactly one member is set."""

    description: Optional[str] = UNSET
    """A human-readable description of the policy's purpose and functionality. Limited to 4,096 characters, this helps
    administrators understand and manage the policy."""

    status_reasons: list[str] = Field(alias="statusReasons")
    """Additional information about the policy status. This provides details about any failures or the current state of
    the policy lifecycle."""


class PolicyDict(TypedDict):
    policy_id: str
    name: str
    policy_engine_id: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    policy_arn: str
    status: StatusVariantBwjuilOrStr
    enforcement_mode: NotRequired[EnforcementModeVariantJagszcOrStr]
    definition: PolicyDefinitionDict
    description: NotRequired[str]
    status_reasons: list[str]
