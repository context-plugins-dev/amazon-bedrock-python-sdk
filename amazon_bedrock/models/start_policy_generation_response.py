from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_start_policy_generation_response import StatusStartPolicyGenerationResponseOrStr
from .resource import Resource, ResourceDict


class StartPolicyGenerationResponse(SdkBaseModel):
    policy_engine_id: str = Field(alias="policyEngineId")
    """The identifier of the policy engine associated with the started policy generation."""

    policy_generation_id: str = Field(alias="policyGenerationId")
    """The unique identifier assigned to the policy generation request for tracking progress."""

    name: str
    """The customer-assigned name for the policy generation request."""

    policy_generation_arn: str = Field(alias="policyGenerationArn")
    """The ARN of the created policy generation request."""

    resource: Resource
    """Exactly one member is set."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the policy generation request was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the policy generation was last updated."""

    status: StatusStartPolicyGenerationResponseOrStr
    """The initial status of the policy generation request."""

    findings: Optional[str] = UNSET
    """Initial findings from the policy generation process."""

    status_reasons: list[str] = Field(alias="statusReasons")
    """Additional information about the generation status."""


class StartPolicyGenerationResponseDict(TypedDict):
    policy_engine_id: str
    policy_generation_id: str
    name: str
    policy_generation_arn: str
    resource: ResourceDict
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    status: StatusStartPolicyGenerationResponseOrStr
    findings: NotRequired[str]
    status_reasons: list[str]
