from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_document_output_text_format import TypeDocumentOutputTextFormatOrStr


class DocumentOutputTextFormat(SdkBaseModel):
    types: Optional[list[TypeDocumentOutputTextFormatOrStr]] = UNSET


class DocumentOutputTextFormatDict(TypedDict):
    types: NotRequired[list[TypeDocumentOutputTextFormatOrStr]]
