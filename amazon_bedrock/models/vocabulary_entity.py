from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.language import LanguageOrStr
from .phrase import Phrase, PhraseDict


class VocabularyEntity(SdkBaseModel):
    entity_id: Optional[str] = Field(default=UNSET, alias="entityId")
    description: Optional[str] = UNSET
    language: Optional[LanguageOrStr] = UNSET
    phrases: Optional[list[Phrase]] = UNSET
    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")


class VocabularyEntityDict(TypedDict):
    entity_id: NotRequired[str]
    description: NotRequired[str]
    language: NotRequired[LanguageOrStr]
    phrases: NotRequired[list[PhraseDict]]
    last_modified_time: NotRequired[RFC3339DateTime]
