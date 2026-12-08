from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GuardrailAutomatedReasoningRule(SdkBaseModel):
    identifier: Optional[str] = UNSET
    """The unique identifier of the automated reasoning rule."""

    policy_version_arn: Optional[str] = Field(default=UNSET, alias="policyVersionArn")
    """The ARN of the automated reasoning policy version that contains this rule."""


class GuardrailAutomatedReasoningRuleDict(TypedDict):
    identifier: NotRequired[str]
    policy_version_arn: NotRequired[str]
