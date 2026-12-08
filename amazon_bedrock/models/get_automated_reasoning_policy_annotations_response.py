from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .automated_reasoning_policy_annotation import (
    AutomatedReasoningPolicyAnnotation,
    AutomatedReasoningPolicyAnnotationDict,
)


class GetAutomatedReasoningPolicyAnnotationsResponse(SdkBaseModel):
    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the Automated Reasoning policy."""

    name: str
    """The name of the Automated Reasoning policy."""

    build_workflow_id: str = Field(alias="buildWorkflowId")
    """The unique identifier of the build workflow."""

    annotations: list[AutomatedReasoningPolicyAnnotation]
    """The current set of annotations containing rules, variables, and types extracted from the source documents. These
    can be modified before finalizing the policy."""

    annotation_set_hash: str = Field(alias="annotationSetHash")
    """A hash value representing the current state of the annotations. This is used for optimistic concurrency control
    when updating annotations."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the annotations were last updated."""


class GetAutomatedReasoningPolicyAnnotationsResponseDict(TypedDict):
    policy_arn: str
    name: str
    build_workflow_id: str
    annotations: list[AutomatedReasoningPolicyAnnotationDict]
    annotation_set_hash: str
    updated_at: RFC3339DateTime
