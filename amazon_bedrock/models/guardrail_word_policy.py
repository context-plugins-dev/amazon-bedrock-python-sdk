from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_managed_words import GuardrailManagedWords, GuardrailManagedWordsDict
from .guardrail_word import GuardrailWord, GuardrailWordDict


class GuardrailWordPolicy(SdkBaseModel):
    words: Optional[list[GuardrailWord]] = UNSET
    """A list of words configured for the guardrail."""

    managed_word_lists: Optional[list[GuardrailManagedWords]] = Field(default=UNSET, alias="managedWordLists")
    """A list of managed words configured for the guardrail."""


class GuardrailWordPolicyDict(TypedDict):
    words: NotRequired[list[GuardrailWordDict]]
    managed_word_lists: NotRequired[list[GuardrailManagedWordsDict]]
