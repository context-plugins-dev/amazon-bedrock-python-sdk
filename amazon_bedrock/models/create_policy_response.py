from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.enforcement_mode_amazon_bedrock_policies_api import EnforcementModeAmazonBedrockPoliciesApiOrStr
from .enums.status_amazon_bedrock_policies_api import StatusAmazonBedrockPoliciesApiOrStr
from .policy_definition import PolicyDefinition, PolicyDefinitionDict


class CreatePolicyResponse(SdkBaseModel):
    policy_id: str = Field(alias="policyId")
    """The unique identifier for the created policy. This is a system-generated identifier consisting of the user name
    plus a 10-character generated suffix, used for all subsequent policy operations."""

    name: str
    """The customer-assigned name of the created policy. This matches the name provided in the request and serves as the
    human-readable identifier for the policy."""

    policy_engine_id: str = Field(alias="policyEngineId")
    """The identifier of the policy engine that manages this policy. This confirms the policy engine assignment and is
    used for policy evaluation routing."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the policy was created. This is automatically set by the service and used for auditing and
    lifecycle management."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the policy was last updated. For newly created policies, this matches the createdAt
    timestamp."""

    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the created policy. This globally unique identifier can be used for
    cross-service references and IAM policy statements."""

    status: StatusAmazonBedrockPoliciesApiOrStr
    """The current status of the policy. A status of ACTIVE indicates the policy is ready for use."""

    enforcement_mode: Optional[EnforcementModeAmazonBedrockPoliciesApiOrStr] = Field(
        default=UNSET, alias="enforcementMode"
    )
    """The enforcement mode of the created policy."""

    definition: PolicyDefinition
    """Exactly one member is set."""

    description: Optional[str] = UNSET
    """The human-readable description of the policy's purpose and functionality. This helps administrators understand
    and manage the policy."""

    status_reasons: list[str] = Field(alias="statusReasons")
    """Additional information about the policy status. This provides details about any failures or the current state of
    the policy creation process."""


class CreatePolicyResponseDict(TypedDict):
    policy_id: str
    name: str
    policy_engine_id: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    policy_arn: str
    status: StatusAmazonBedrockPoliciesApiOrStr
    enforcement_mode: NotRequired[EnforcementModeAmazonBedrockPoliciesApiOrStr]
    definition: PolicyDefinitionDict
    description: NotRequired[str]
    status_reasons: list[str]
