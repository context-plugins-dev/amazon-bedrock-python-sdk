from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation import Validation, ValidationDict


class LlmExtractionConfig(SdkBaseModel):
    llm_extraction_instruction: Optional[str] = Field(default=UNSET, alias="llmExtractionInstruction")
    """Instructions for extraction. Supports built-in operators like LATEST_VALUE or custom natural-language
    instructions."""

    definition: str
    """Description of what this metadata field represents."""

    validation: Optional[Validation] = UNSET
    """Exactly one member is set."""


class LlmExtractionConfigDict(TypedDict):
    llm_extraction_instruction: NotRequired[str]
    definition: str
    validation: NotRequired[ValidationDict]
