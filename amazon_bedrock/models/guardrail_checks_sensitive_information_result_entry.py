from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_guardrail_checks_sensitive_information_result_entry import (
    TypeGuardrailChecksSensitiveInformationResultEntryOrStr,
)


class GuardrailChecksSensitiveInformationResultEntry(SdkBaseModel):
    type_: TypeGuardrailChecksSensitiveInformationResultEntryOrStr = Field(alias="type")
    """The PII entity type that was detected."""

    confidence_score: float = Field(alias="confidenceScore")
    """The confidence score for the detection, ranging from 0.0 to 1.0. Higher values indicate greater confidence."""

    begin_offset: int = Field(alias="beginOffset")
    """The start character offset of the detected entity within the content block."""

    end_offset: int = Field(alias="endOffset")
    """The end character offset of the detected entity within the content block."""

    message_index: int = Field(alias="messageIndex")
    """The zero-based index of the message in the input messages array where the entity was detected."""

    content_index: int = Field(alias="contentIndex")
    """The zero-based index of the content block within the message where the entity was detected."""


class GuardrailChecksSensitiveInformationResultEntryDict(TypedDict):
    type_: TypeGuardrailChecksSensitiveInformationResultEntryOrStr
    confidence_score: float
    begin_offset: int
    end_offset: int
    message_index: int
    content_index: int
