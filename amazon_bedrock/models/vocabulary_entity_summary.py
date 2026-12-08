from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.language import LanguageOrStr


class VocabularyEntitySummary(SdkBaseModel):
    entity_id: Optional[str] = Field(default=UNSET, alias="entityId")
    description: Optional[str] = UNSET
    language: Optional[LanguageOrStr] = UNSET
    num_of_phrases: Optional[int] = Field(default=UNSET, alias="numOfPhrases")
    """num of phrases in the entity"""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")


class VocabularyEntitySummaryDict(TypedDict):
    entity_id: NotRequired[str]
    description: NotRequired[str]
    language: NotRequired[LanguageOrStr]
    num_of_phrases: NotRequired[int]
    last_modified_time: NotRequired[RFC3339DateTime]
