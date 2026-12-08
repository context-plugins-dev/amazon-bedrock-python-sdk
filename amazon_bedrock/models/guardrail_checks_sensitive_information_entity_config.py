from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_guardrail_checks_sensitive_information_entity_config import (
    TypeGuardrailChecksSensitiveInformationEntityConfigOrStr,
)


class GuardrailChecksSensitiveInformationEntityConfig(SdkBaseModel):
    type_: TypeGuardrailChecksSensitiveInformationEntityConfigOrStr = Field(alias="type")
    """The PII entity type to detect."""


class GuardrailChecksSensitiveInformationEntityConfigDict(TypedDict):
    type_: TypeGuardrailChecksSensitiveInformationEntityConfigOrStr
