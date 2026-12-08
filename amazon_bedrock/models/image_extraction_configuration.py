from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.image_extraction_status import ImageExtractionStatusOrStr


class ImageExtractionConfiguration(SdkBaseModel):
    image_extraction_status: ImageExtractionStatusOrStr = Field(alias="imageExtractionStatus")
    """Whether image extraction is enabled or disabled."""


class ImageExtractionConfigurationDict(TypedDict):
    image_extraction_status: ImageExtractionStatusOrStr
