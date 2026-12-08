from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .guardrail_pii_entity_filter import GuardrailPiiEntityFilter, GuardrailPiiEntityFilterDict
from .guardrail_regex_filter import GuardrailRegexFilter, GuardrailRegexFilterDict


class GuardrailSensitiveInformationPolicyAssessment(SdkBaseModel):
    pii_entities: list[GuardrailPiiEntityFilter] = Field(alias="piiEntities")
    """The PII entities in the assessment."""

    regexes: list[GuardrailRegexFilter]
    """The regex queries in the assessment."""


class GuardrailSensitiveInformationPolicyAssessmentDict(TypedDict):
    pii_entities: list[GuardrailPiiEntityFilterDict]
    regexes: list[GuardrailRegexFilterDict]
