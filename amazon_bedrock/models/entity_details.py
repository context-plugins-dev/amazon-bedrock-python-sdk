from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vocabulary_entity import VocabularyEntity, VocabularyEntityDict


class EntityDetails(SdkBaseModel):
    """Exactly one member is set."""

    vocabulary: Optional[VocabularyEntity] = UNSET


class EntityDetailsDict(TypedDict):
    vocabulary: NotRequired[VocabularyEntityDict]
