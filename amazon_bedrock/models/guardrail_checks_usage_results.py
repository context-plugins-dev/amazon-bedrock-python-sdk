from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_checks_content_filter_usage import (
    GuardrailChecksContentFilterUsage,
    GuardrailChecksContentFilterUsageDict,
)
from .guardrail_checks_prompt_attack_usage import GuardrailChecksPromptAttackUsage, GuardrailChecksPromptAttackUsageDict
from .guardrail_checks_sensitive_information_usage import (
    GuardrailChecksSensitiveInformationUsage,
    GuardrailChecksSensitiveInformationUsageDict,
)


class GuardrailChecksUsageResults(SdkBaseModel):
    content_filter: Optional[GuardrailChecksContentFilterUsage] = Field(default=UNSET, alias="contentFilter")
    prompt_attack: Optional[GuardrailChecksPromptAttackUsage] = Field(default=UNSET, alias="promptAttack")
    sensitive_information: Optional[GuardrailChecksSensitiveInformationUsage] = Field(
        default=UNSET, alias="sensitiveInformation"
    )


class GuardrailChecksUsageResultsDict(TypedDict):
    content_filter: NotRequired[GuardrailChecksContentFilterUsageDict]
    prompt_attack: NotRequired[GuardrailChecksPromptAttackUsageDict]
    sensitive_information: NotRequired[GuardrailChecksSensitiveInformationUsageDict]
