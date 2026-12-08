from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .guardrail_checks_sensitive_information_entity_config import (
    GuardrailChecksSensitiveInformationEntityConfig,
    GuardrailChecksSensitiveInformationEntityConfigDict,
)


class GuardrailChecksSensitiveInformationConfig(SdkBaseModel):
    entities: list[GuardrailChecksSensitiveInformationEntityConfig]
    """The sensitive information entity types to detect."""


class GuardrailChecksSensitiveInformationConfigDict(TypedDict):
    entities: list[GuardrailChecksSensitiveInformationEntityConfigDict]
