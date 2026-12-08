from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_managed_words_config import GuardrailManagedWordsConfig, GuardrailManagedWordsConfigDict
from .guardrail_word_config import GuardrailWordConfig, GuardrailWordConfigDict


class GuardrailWordPolicyConfig(SdkBaseModel):
    words_config: Optional[list[GuardrailWordConfig]] = Field(default=UNSET, alias="wordsConfig")
    """A list of words to configure for the guardrail."""

    managed_word_lists_config: Optional[list[GuardrailManagedWordsConfig]] = Field(
        default=UNSET, alias="managedWordListsConfig"
    )
    """A list of managed words to configure for the guardrail."""


class GuardrailWordPolicyConfigDict(TypedDict):
    words_config: NotRequired[list[GuardrailWordConfigDict]]
    managed_word_lists_config: NotRequired[list[GuardrailManagedWordsConfigDict]]
