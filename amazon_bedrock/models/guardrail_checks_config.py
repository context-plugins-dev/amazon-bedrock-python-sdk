from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_checks_content_filter_config import (
    GuardrailChecksContentFilterConfig,
    GuardrailChecksContentFilterConfigDict,
)
from .guardrail_checks_prompt_attack_config import (
    GuardrailChecksPromptAttackConfig,
    GuardrailChecksPromptAttackConfigDict,
)
from .guardrail_checks_sensitive_information_config import (
    GuardrailChecksSensitiveInformationConfig,
    GuardrailChecksSensitiveInformationConfigDict,
)


class GuardrailChecksConfig(SdkBaseModel):
    content_filter: Optional[GuardrailChecksContentFilterConfig] = Field(default=UNSET, alias="contentFilter")
    prompt_attack: Optional[GuardrailChecksPromptAttackConfig] = Field(default=UNSET, alias="promptAttack")
    sensitive_information: Optional[GuardrailChecksSensitiveInformationConfig] = Field(
        default=UNSET, alias="sensitiveInformation"
    )


class GuardrailChecksConfigDict(TypedDict):
    content_filter: NotRequired[GuardrailChecksContentFilterConfigDict]
    prompt_attack: NotRequired[GuardrailChecksPromptAttackConfigDict]
    sensitive_information: NotRequired[GuardrailChecksSensitiveInformationConfigDict]
