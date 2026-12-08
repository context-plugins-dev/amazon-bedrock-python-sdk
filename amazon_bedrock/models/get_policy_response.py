from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.enforcement_mode_variant_jagszc import EnforcementModeVariantJagszcOrStr
from .enums.status_variant_bwjuil import StatusVariantBwjuilOrStr
from .policy_definition import PolicyDefinition, PolicyDefinitionDict


class GetPolicyResponse(SdkBaseModel):
    policy_id: str = Field(alias="policyId")
    """The unique identifier of the retrieved policy. This matches the policy ID provided in the request and serves as
    the system identifier for the policy."""

    name: str
    """The customer-assigned name of the policy. This is the human-readable identifier that was specified when the
    policy was created."""

    policy_engine_id: str = Field(alias="policyEngineId")
    """The identifier of the policy engine that manages this policy. This confirms the policy engine context for the
    retrieved policy."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the policy was originally created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the policy was last modified. This tracks the most recent changes to the policy
    configuration."""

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
    """The human-readable description of the policy's purpose and functionality. This helps administrators understand
    and manage the policy."""

    status_reasons: list[str] = Field(alias="statusReasons")
    """Additional information about the policy status. This provides details about any failures or the current state of
    the policy."""


class GetPolicyResponseDict(TypedDict):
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
