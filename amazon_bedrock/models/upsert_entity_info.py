from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vocabulary_entity_info import VocabularyEntityInfo, VocabularyEntityInfoDict


class UpsertEntityInfo(SdkBaseModel):
    """Exactly one member is set."""

    vocabulary: Optional[VocabularyEntityInfo] = UNSET


class UpsertEntityInfoDict(TypedDict):
    vocabulary: NotRequired[VocabularyEntityInfoDict]
