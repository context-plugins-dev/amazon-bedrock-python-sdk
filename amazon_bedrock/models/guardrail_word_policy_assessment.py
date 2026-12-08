from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .guardrail_custom_word import GuardrailCustomWord, GuardrailCustomWordDict
from .guardrail_managed_word import GuardrailManagedWord, GuardrailManagedWordDict


class GuardrailWordPolicyAssessment(SdkBaseModel):
    custom_words: list[GuardrailCustomWord] = Field(alias="customWords")
    """Custom words in the assessment."""

    managed_word_lists: list[GuardrailManagedWord] = Field(alias="managedWordLists")
    """Managed word lists in the assessment."""


class GuardrailWordPolicyAssessmentDict(TypedDict):
    custom_words: list[GuardrailCustomWordDict]
    managed_word_lists: list[GuardrailManagedWordDict]
