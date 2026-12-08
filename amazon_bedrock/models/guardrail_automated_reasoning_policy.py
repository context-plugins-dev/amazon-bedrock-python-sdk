from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GuardrailAutomatedReasoningPolicy(SdkBaseModel):
    policies: list[str]
    """The list of Automated Reasoning policy ARNs that should be applied as part of this guardrail configuration."""

    confidence_threshold: Optional[float] = Field(default=UNSET, alias="confidenceThreshold")
    """The minimum confidence level required for Automated Reasoning policy violations to trigger guardrail actions.
    Values range from 0.0 to 1.0."""


class GuardrailAutomatedReasoningPolicyDict(TypedDict):
    policies: list[str]
    confidence_threshold: NotRequired[float]
