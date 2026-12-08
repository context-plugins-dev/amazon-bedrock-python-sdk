from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_apply_guardrail_response import ActionApplyGuardrailResponseOrStr
from .guardrail_assessment import GuardrailAssessment, GuardrailAssessmentDict
from .guardrail_coverage import GuardrailCoverage, GuardrailCoverageDict
from .guardrail_output_content import GuardrailOutputContent, GuardrailOutputContentDict
from .guardrail_usage import GuardrailUsage, GuardrailUsageDict


class ApplyGuardrailResponse(SdkBaseModel):
    usage: GuardrailUsage
    action: ActionApplyGuardrailResponseOrStr
    """The action taken in the response from the guardrail."""

    action_reason: Optional[str] = Field(default=UNSET, alias="actionReason")
    """The reason for the action taken when harmful content is detected."""

    outputs: list[GuardrailOutputContent]
    """The output details in the response from the guardrail."""

    assessments: list[GuardrailAssessment]
    """The assessment details in the response from the guardrail."""

    guardrail_coverage: Optional[GuardrailCoverage] = Field(default=UNSET, alias="guardrailCoverage")


class ApplyGuardrailResponseDict(TypedDict):
    usage: GuardrailUsageDict
    action: ActionApplyGuardrailResponseOrStr
    action_reason: NotRequired[str]
    outputs: list[GuardrailOutputContentDict]
    assessments: list[GuardrailAssessmentDict]
    guardrail_coverage: NotRequired[GuardrailCoverageDict]
