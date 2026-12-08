from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audio_standard_extraction import AudioStandardExtraction, AudioStandardExtractionDict
from .audio_standard_generative_field import AudioStandardGenerativeField, AudioStandardGenerativeFieldDict


class AudioStandardOutputConfiguration(SdkBaseModel):
    extraction: Optional[AudioStandardExtraction] = UNSET
    generative_field: Optional[AudioStandardGenerativeField] = Field(default=UNSET, alias="generativeField")


class AudioStandardOutputConfigurationDict(TypedDict):
    extraction: NotRequired[AudioStandardExtractionDict]
    generative_field: NotRequired[AudioStandardGenerativeFieldDict]
