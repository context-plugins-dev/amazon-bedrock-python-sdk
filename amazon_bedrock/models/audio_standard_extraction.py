from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .audio_extraction_category import AudioExtractionCategory, AudioExtractionCategoryDict


class AudioStandardExtraction(SdkBaseModel):
    category: AudioExtractionCategory


class AudioStandardExtractionDict(TypedDict):
    category: AudioExtractionCategoryDict
