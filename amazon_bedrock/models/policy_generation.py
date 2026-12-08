from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_policy_generation import StatusPolicyGenerationOrStr
from .resource import Resource, ResourceDict


class PolicyGeneration(SdkBaseModel):
    policy_engine_id: str = Field(alias="policyEngineId")
    """The identifier of the policy engine associated with this generation request."""

    policy_generation_id: str = Field(alias="policyGenerationId")
    """The unique identifier for this policy generation request."""

    name: str
    """The customer-assigned name for this policy generation request."""

    policy_generation_arn: str = Field(alias="policyGenerationArn")
    """The ARN of this policy generation request."""

    resource: Resource
    """Exactly one member is set."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when this policy generation request was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when this policy generation was last updated."""

    status: StatusPolicyGenerationOrStr
    """The current status of this policy generation request."""

    findings: Optional[str] = UNSET
    """Findings and insights from this policy generation process."""

    status_reasons: list[str] = Field(alias="statusReasons")
    """Additional information about the generation status."""


class PolicyGenerationDict(TypedDict):
    policy_engine_id: str
    policy_generation_id: str
    name: str
    policy_generation_arn: str
    resource: ResourceDict
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    status: StatusPolicyGenerationOrStr
    findings: NotRequired[str]
    status_reasons: list[str]
