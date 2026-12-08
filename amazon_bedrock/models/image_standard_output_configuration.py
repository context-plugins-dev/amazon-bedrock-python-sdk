from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_standard_extraction import ImageStandardExtraction, ImageStandardExtractionDict
from .image_standard_generative_field import ImageStandardGenerativeField, ImageStandardGenerativeFieldDict


class ImageStandardOutputConfiguration(SdkBaseModel):
    extraction: Optional[ImageStandardExtraction] = UNSET
    generative_field: Optional[ImageStandardGenerativeField] = Field(default=UNSET, alias="generativeField")


class ImageStandardOutputConfigurationDict(TypedDict):
    extraction: NotRequired[ImageStandardExtractionDict]
    generative_field: NotRequired[ImageStandardGenerativeFieldDict]
