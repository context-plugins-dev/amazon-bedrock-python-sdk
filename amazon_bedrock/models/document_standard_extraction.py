from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .document_bounding_box import DocumentBoundingBox, DocumentBoundingBoxDict
from .document_extraction_granularity import DocumentExtractionGranularity, DocumentExtractionGranularityDict


class DocumentStandardExtraction(SdkBaseModel):
    granularity: DocumentExtractionGranularity
    bounding_box: DocumentBoundingBox = Field(alias="boundingBox")


class DocumentStandardExtractionDict(TypedDict):
    granularity: DocumentExtractionGranularityDict
    bounding_box: DocumentBoundingBoxDict
