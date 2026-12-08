from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.enforcement_mode_delete_policy_response import EnforcementModeDeletePolicyResponseOrStr
from .enums.status_delete_policy_response import StatusDeletePolicyResponseOrStr
from .policy_definition import PolicyDefinition, PolicyDefinitionDict


class DeletePolicyResponse(SdkBaseModel):
    policy_id: str = Field(alias="policyId")
    """The unique identifier of the policy being deleted. This confirms which policy the deletion operation targets."""

    name: str
    """The customer-assigned name of the deleted policy. This confirms which policy was successfully removed from the
    system and matches the name that was originally assigned during policy creation."""

    policy_engine_id: str = Field(alias="policyEngineId")
    """The identifier of the policy engine from which the policy was deleted. This confirms the policy engine context
    for the deletion operation."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the deleted policy was originally created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the deleted policy was last modified before deletion. This tracks the final state of the
    policy before it was removed from the system."""

    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the deleted policy. This globally unique identifier confirms which policy
    resource was successfully removed."""

    status: StatusDeletePolicyResponseOrStr
    """The status of the policy deletion operation. This provides information about any issues that occurred during the
    deletion process."""

    enforcement_mode: Optional[EnforcementModeDeletePolicyResponseOrStr] = Field(default=UNSET, alias="enforcementMode")
    """The enforcement mode of the deleted policy."""

    definition: PolicyDefinition
    """Exactly one member is set."""

    description: Optional[str] = UNSET
    """The human-readable description of the deleted policy."""

    status_reasons: list[str] = Field(alias="statusReasons")
    """Additional information about the deletion status. This provides details about the deletion process or any issues
    that may have occurred."""


class DeletePolicyResponseDict(TypedDict):
    policy_id: str
    name: str
    policy_engine_id: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    policy_arn: str
    status: StatusDeletePolicyResponseOrStr
    enforcement_mode: NotRequired[EnforcementModeDeletePolicyResponseOrStr]
    definition: PolicyDefinitionDict
    description: NotRequired[str]
    status_reasons: list[str]
