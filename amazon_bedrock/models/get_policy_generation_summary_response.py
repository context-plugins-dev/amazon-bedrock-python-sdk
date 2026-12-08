from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_get_policy_generation_summary_response import StatusGetPolicyGenerationSummaryResponseOrStr
from .resource import Resource, ResourceDict


class GetPolicyGenerationSummaryResponse(SdkBaseModel):
    policy_engine_id: str = Field(alias="policyEngineId")
    """The identifier of the policy engine associated with this policy generation."""

    policy_generation_id: str = Field(alias="policyGenerationId")
    """The unique identifier of the policy generation request."""

    name: str
    """The customer-assigned name for the policy generation request."""

    policy_generation_arn: str = Field(alias="policyGenerationArn")
    """The Amazon Resource Name (ARN) of the policy generation request."""

    resource: Resource
    """Exactly one member is set."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the policy generation request was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the policy generation was last updated."""

    status: StatusGetPolicyGenerationSummaryResponseOrStr
    """The current status of the policy generation request."""

    findings: Optional[str] = UNSET
    """The findings from the policy generation process, if available."""


class GetPolicyGenerationSummaryResponseDict(TypedDict):
    policy_engine_id: str
    policy_generation_id: str
    name: str
    policy_generation_arn: str
    resource: ResourceDict
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    status: StatusGetPolicyGenerationSummaryResponseOrStr
    findings: NotRequired[str]
