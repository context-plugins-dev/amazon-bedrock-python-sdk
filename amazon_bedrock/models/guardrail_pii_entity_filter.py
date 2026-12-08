from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_guardrail_pii_entity_filter import ActionGuardrailPiiEntityFilterOrStr
from .enums.type_guardrail_pii_entity_filter import TypeGuardrailPiiEntityFilterOrStr


class GuardrailPiiEntityFilter(SdkBaseModel):
    match: str
    """The PII entity filter match."""

    type_: TypeGuardrailPiiEntityFilterOrStr = Field(alias="type")
    """The PII entity filter type."""

    action: ActionGuardrailPiiEntityFilterOrStr
    """The PII entity filter action."""

    detected: Optional[bool] = UNSET
    """Indicates whether personally identifiable information (PII) that breaches the guardrail configuration is
    detected."""


class GuardrailPiiEntityFilterDict(TypedDict):
    match: str
    type_: TypeGuardrailPiiEntityFilterOrStr
    action: ActionGuardrailPiiEntityFilterOrStr
    detected: NotRequired[bool]
