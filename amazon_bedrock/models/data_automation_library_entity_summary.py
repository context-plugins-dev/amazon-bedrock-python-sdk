from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vocabulary_entity_summary import VocabularyEntitySummary, VocabularyEntitySummaryDict


class DataAutomationLibraryEntitySummary(SdkBaseModel):
    """Exactly one member is set."""

    vocabulary: Optional[VocabularyEntitySummary] = UNSET


class DataAutomationLibraryEntitySummaryDict(TypedDict):
    vocabulary: NotRequired[VocabularyEntitySummaryDict]
