from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_pii_entity import GuardrailPiiEntity, GuardrailPiiEntityDict
from .guardrail_regex import GuardrailRegex, GuardrailRegexDict


class GuardrailSensitiveInformationPolicy(SdkBaseModel):
    pii_entities: Optional[list[GuardrailPiiEntity]] = Field(default=UNSET, alias="piiEntities")
    """The list of PII entities configured for the guardrail."""

    regexes: Optional[list[GuardrailRegex]] = UNSET
    """The list of regular expressions configured for the guardrail."""


class GuardrailSensitiveInformationPolicyDict(TypedDict):
    pii_entities: NotRequired[list[GuardrailPiiEntityDict]]
    regexes: NotRequired[list[GuardrailRegexDict]]
