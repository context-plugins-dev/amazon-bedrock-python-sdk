from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_annotation import (
    AutomatedReasoningPolicyAnnotation,
    AutomatedReasoningPolicyAnnotationDict,
)
from .automated_reasoning_policy_build_step import (
    AutomatedReasoningPolicyBuildStep,
    AutomatedReasoningPolicyBuildStepDict,
)
from .enums.status_automated_reasoning_policy_build_log_entry import StatusAutomatedReasoningPolicyBuildLogEntryOrStr


class AutomatedReasoningPolicyBuildLogEntry(SdkBaseModel):
    annotation: AutomatedReasoningPolicyAnnotation
    """Exactly one member is set."""

    status: StatusAutomatedReasoningPolicyBuildLogEntryOrStr
    """The status of the build step (e.g., SUCCESS, FAILED, IN_PROGRESS)."""

    build_steps: list[AutomatedReasoningPolicyBuildStep] = Field(alias="buildSteps")
    """Detailed information about the specific build steps that were executed, including any sub-operations or
    transformations."""


class AutomatedReasoningPolicyBuildLogEntryDict(TypedDict):
    annotation: AutomatedReasoningPolicyAnnotationDict
    status: StatusAutomatedReasoningPolicyBuildLogEntryOrStr
    build_steps: list[AutomatedReasoningPolicyBuildStepDict]
