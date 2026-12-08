from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_document_extraction_granularity import TypeDocumentExtractionGranularityOrStr


class DocumentExtractionGranularity(SdkBaseModel):
    types: Optional[list[TypeDocumentExtractionGranularityOrStr]] = UNSET


class DocumentExtractionGranularityDict(TypedDict):
    types: NotRequired[list[TypeDocumentExtractionGranularityOrStr]]
