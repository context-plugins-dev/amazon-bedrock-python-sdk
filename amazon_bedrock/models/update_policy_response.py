from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.enforcement_mode_update_policy_response import EnforcementModeUpdatePolicyResponseOrStr
from .enums.status_update_policy_response import StatusUpdatePolicyResponseOrStr
from .policy_definition import PolicyDefinition, PolicyDefinitionDict


class UpdatePolicyResponse(SdkBaseModel):
    policy_id: str = Field(alias="policyId")
    """The unique identifier of the updated policy."""

    name: str
    """The name of the updated policy."""

    policy_engine_id: str = Field(alias="policyEngineId")
    """The identifier of the policy engine managing the updated policy."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The original creation timestamp of the policy."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the policy was last updated."""

    policy_arn: str = Field(alias="policyArn")
    """The ARN of the updated policy."""

    status: StatusUpdatePolicyResponseOrStr
    """The current status of the updated policy."""

    enforcement_mode: Optional[EnforcementModeUpdatePolicyResponseOrStr] = Field(default=UNSET, alias="enforcementMode")
    """The current enforcement mode of the updated policy."""

    definition: PolicyDefinition
    """Exactly one member is set."""

    description: Optional[str] = UNSET
    """The updated description of the policy."""

    status_reasons: list[str] = Field(alias="statusReasons")
    """Additional information about the update status."""


class UpdatePolicyResponseDict(TypedDict):
    policy_id: str
    name: str
    policy_engine_id: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    policy_arn: str
    status: StatusUpdatePolicyResponseOrStr
    enforcement_mode: NotRequired[EnforcementModeUpdatePolicyResponseOrStr]
    definition: PolicyDefinitionDict
    description: NotRequired[str]
    status_reasons: list[str]
