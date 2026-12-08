from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_checks_content_filter_result import (
    GuardrailChecksContentFilterResult,
    GuardrailChecksContentFilterResultDict,
)
from .guardrail_checks_prompt_attack_result import (
    GuardrailChecksPromptAttackResult,
    GuardrailChecksPromptAttackResultDict,
)
from .guardrail_checks_sensitive_information_result import (
    GuardrailChecksSensitiveInformationResult,
    GuardrailChecksSensitiveInformationResultDict,
)


class GuardrailChecksResults(SdkBaseModel):
    content_filter: Optional[GuardrailChecksContentFilterResult] = Field(default=UNSET, alias="contentFilter")
    prompt_attack: Optional[GuardrailChecksPromptAttackResult] = Field(default=UNSET, alias="promptAttack")
    sensitive_information: Optional[GuardrailChecksSensitiveInformationResult] = Field(
        default=UNSET, alias="sensitiveInformation"
    )


class GuardrailChecksResultsDict(TypedDict):
    content_filter: NotRequired[GuardrailChecksContentFilterResultDict]
    prompt_attack: NotRequired[GuardrailChecksPromptAttackResultDict]
    sensitive_information: NotRequired[GuardrailChecksSensitiveInformationResultDict]
