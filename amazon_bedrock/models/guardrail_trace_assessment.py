from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_assessment import GuardrailAssessment, GuardrailAssessmentDict


class GuardrailTraceAssessment(SdkBaseModel):
    model_output: Optional[list[str]] = Field(default=UNSET, alias="modelOutput")
    """The output from the model."""

    input_assessment: Optional[dict[str, GuardrailAssessment]] = Field(default=UNSET, alias="inputAssessment")
    """The input assessment."""

    output_assessments: Optional[dict[str, Any]] = Field(default=UNSET, alias="outputAssessments")
    """the output assessments."""

    action_reason: Optional[str] = Field(default=UNSET, alias="actionReason")
    """Provides the reason for the action taken when harmful content is detected."""


class GuardrailTraceAssessmentDict(TypedDict):
    model_output: NotRequired[list[str]]
    input_assessment: NotRequired[dict[str, GuardrailAssessmentDict]]
    output_assessments: NotRequired[dict[str, Any]]
    action_reason: NotRequired[str]
