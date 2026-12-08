from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_policy_generations_api import StatusAmazonBedrockPolicyGenerationsApiOrStr
from .resource import Resource, ResourceDict


class GetPolicyGenerationResponse(SdkBaseModel):
    policy_engine_id: str = Field(alias="policyEngineId")
    """The identifier of the policy engine associated with this policy generation. This confirms the policy engine
    context for the generation operation."""

    policy_generation_id: str = Field(alias="policyGenerationId")
    """The unique identifier of the policy generation request. This matches the generation ID provided in the request
    and serves as the tracking identifier."""

    name: str
    """The customer-assigned name for the policy generation request. This helps identify and track generation operations
    across multiple requests."""

    policy_generation_arn: str = Field(alias="policyGenerationArn")
    """The Amazon Resource Name (ARN) of the policy generation. This globally unique identifier can be used for
    tracking, auditing, and cross-service references."""

    resource: Resource
    """Exactly one member is set."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the policy generation request was created. This is used for tracking and auditing generation
    operations and their lifecycle."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the policy generation was last updated. This tracks the progress of the generation process and
    any status changes."""

    status: StatusAmazonBedrockPolicyGenerationsApiOrStr
    """The current status of the policy generation. This indicates whether the generation is in progress, completed
    successfully, or failed during processing."""

    findings: Optional[str] = UNSET
    """The findings and results from the policy generation process. This includes any issues, recommendations,
    validation results, or insights from the generated policies."""

    status_reasons: list[str] = Field(alias="statusReasons")
    """Additional information about the generation status. This provides details about any failures, warnings, or the
    current state of the generation process."""


class GetPolicyGenerationResponseDict(TypedDict):
    policy_engine_id: str
    policy_generation_id: str
    name: str
    policy_generation_arn: str
    resource: ResourceDict
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    status: StatusAmazonBedrockPolicyGenerationsApiOrStr
    findings: NotRequired[str]
    status_reasons: list[str]
