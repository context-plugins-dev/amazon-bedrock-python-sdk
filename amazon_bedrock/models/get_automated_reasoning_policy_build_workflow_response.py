from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.build_workflow_type_get_automated_reasoning_policy_build_workflow_response import (
    BuildWorkflowTypeGetAutomatedReasoningPolicyBuildWorkflowResponseOrStr,
)
from .enums.document_content_type import DocumentContentTypeOrStr
from .enums.status_amazon_bedrock_build_workflows_api import StatusAmazonBedrockBuildWorkflowsApiOrStr


class GetAutomatedReasoningPolicyBuildWorkflowResponse(SdkBaseModel):
    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the Automated Reasoning policy."""

    build_workflow_id: str = Field(alias="buildWorkflowId")
    """The unique identifier of the build workflow."""

    status: StatusAmazonBedrockBuildWorkflowsApiOrStr
    """The current status of the build workflow (e.g., RUNNING, COMPLETED, FAILED, CANCELLED)."""

    build_workflow_type: BuildWorkflowTypeGetAutomatedReasoningPolicyBuildWorkflowResponseOrStr = Field(
        alias="buildWorkflowType"
    )
    """The type of build workflow being executed (e.g., DOCUMENT_INGESTION, POLICY_REPAIR)."""

    document_name: Optional[str] = Field(default=UNSET, alias="documentName")
    """The name of the source document used in the build workflow."""

    document_content_type: Optional[DocumentContentTypeOrStr] = Field(default=UNSET, alias="documentContentType")
    """The content type of the source document (e.g., text/plain, application/pdf)."""

    document_description: Optional[str] = Field(default=UNSET, alias="documentDescription")
    """A detailed description of the document's content and how it should be used in the policy generation process."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the build workflow was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the build workflow was last updated."""


class GetAutomatedReasoningPolicyBuildWorkflowResponseDict(TypedDict):
    policy_arn: str
    build_workflow_id: str
    status: StatusAmazonBedrockBuildWorkflowsApiOrStr
    build_workflow_type: BuildWorkflowTypeGetAutomatedReasoningPolicyBuildWorkflowResponseOrStr
    document_name: NotRequired[str]
    document_content_type: NotRequired[DocumentContentTypeOrStr]
    document_description: NotRequired[str]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
