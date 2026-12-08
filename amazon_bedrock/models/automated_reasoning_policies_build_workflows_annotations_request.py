from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_annotation import (
    AutomatedReasoningPolicyAnnotation,
    AutomatedReasoningPolicyAnnotationDict,
)


class AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequest(SdkBaseModel):
    annotations: list[AutomatedReasoningPolicyAnnotation]
    """The updated annotations containing modified rules, variables, and types for the policy."""

    last_updated_annotation_set_hash: str = Field(alias="lastUpdatedAnnotationSetHash")
    """The hash value of the annotation set that you're updating. This is used for optimistic concurrency control to
    prevent conflicting updates."""


class AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequestDict(TypedDict):
    annotations: list[AutomatedReasoningPolicyAnnotationDict]
    last_updated_annotation_set_hash: str
