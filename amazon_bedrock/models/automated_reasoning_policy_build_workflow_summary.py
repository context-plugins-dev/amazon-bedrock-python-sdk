from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.build_workflow_type import BuildWorkflowTypeOrStr
from .enums.status_amazon_bedrock_build_workflows_api import StatusAmazonBedrockBuildWorkflowsApiOrStr


class AutomatedReasoningPolicyBuildWorkflowSummary(SdkBaseModel):
    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the Automated Reasoning policy associated with this build workflow."""

    build_workflow_id: str = Field(alias="buildWorkflowId")
    """The unique identifier of the build workflow."""

    status: StatusAmazonBedrockBuildWorkflowsApiOrStr
    """The current status of the build workflow (e.g., RUNNING, COMPLETED, FAILED, CANCELLED)."""

    build_workflow_type: BuildWorkflowTypeOrStr = Field(alias="buildWorkflowType")
    """The type of build workflow (e.g., DOCUMENT_INGESTION, POLICY_REPAIR)."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the build workflow was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the build workflow was last updated."""


class AutomatedReasoningPolicyBuildWorkflowSummaryDict(TypedDict):
    policy_arn: str
    build_workflow_id: str
    status: StatusAmazonBedrockBuildWorkflowsApiOrStr
    build_workflow_type: BuildWorkflowTypeOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
