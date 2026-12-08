from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class UpdateAutomatedReasoningPolicyAnnotationsResponse(SdkBaseModel):
    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the Automated Reasoning policy."""

    build_workflow_id: str = Field(alias="buildWorkflowId")
    """The unique identifier of the build workflow."""

    annotation_set_hash: str = Field(alias="annotationSetHash")
    """The new hash value representing the updated state of the annotations."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the annotations were updated."""


class UpdateAutomatedReasoningPolicyAnnotationsResponseDict(TypedDict):
    policy_arn: str
    build_workflow_id: str
    annotation_set_hash: str
    updated_at: RFC3339DateTime
