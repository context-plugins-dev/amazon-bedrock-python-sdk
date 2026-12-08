from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_pii_entity_config import GuardrailPiiEntityConfig, GuardrailPiiEntityConfigDict
from .guardrail_regex_config import GuardrailRegexConfig, GuardrailRegexConfigDict


class GuardrailSensitiveInformationPolicyConfig(SdkBaseModel):
    pii_entities_config: Optional[list[GuardrailPiiEntityConfig]] = Field(default=UNSET, alias="piiEntitiesConfig")
    """A list of PII entities to configure to the guardrail."""

    regexes_config: Optional[list[GuardrailRegexConfig]] = Field(default=UNSET, alias="regexesConfig")
    """A list of regular expressions to configure to the guardrail."""


class GuardrailSensitiveInformationPolicyConfigDict(TypedDict):
    pii_entities_config: NotRequired[list[GuardrailPiiEntityConfigDict]]
    regexes_config: NotRequired[list[GuardrailRegexConfigDict]]
