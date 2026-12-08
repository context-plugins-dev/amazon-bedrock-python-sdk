from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.language import LanguageOrStr
from .phrase import Phrase, PhraseDict


class VocabularyEntityInfo(SdkBaseModel):
    entity_id: Optional[str] = Field(default=UNSET, alias="entityId")
    description: Optional[str] = UNSET
    language: LanguageOrStr
    phrases: list[Phrase]


class VocabularyEntityInfoDict(TypedDict):
    entity_id: NotRequired[str]
    description: NotRequired[str]
    language: LanguageOrStr
    phrases: list[PhraseDict]
