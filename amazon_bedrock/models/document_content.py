from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_content import CustomContent, CustomContentDict
from .enums.data_source_type_document_content import DataSourceTypeDocumentContentOrStr
from .s3_content import S3Content, S3ContentDict


class DocumentContent(SdkBaseModel):
    data_source_type: DataSourceTypeDocumentContentOrStr = Field(alias="dataSourceType")
    """The type of data source that is connected to the knowledge base to which to ingest this document."""

    custom: Optional[CustomContent] = UNSET
    s3: Optional[S3Content] = UNSET


class DocumentContentDict(TypedDict):
    data_source_type: DataSourceTypeDocumentContentOrStr
    custom: NotRequired[CustomContentDict]
    s3: NotRequired[S3ContentDict]
