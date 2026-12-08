from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .image_bounding_box import ImageBoundingBox, ImageBoundingBoxDict
from .image_extraction_category import ImageExtractionCategory, ImageExtractionCategoryDict


class ImageStandardExtraction(SdkBaseModel):
    category: ImageExtractionCategory
    bounding_box: ImageBoundingBox = Field(alias="boundingBox")


class ImageStandardExtractionDict(TypedDict):
    category: ImageExtractionCategoryDict
    bounding_box: ImageBoundingBoxDict
