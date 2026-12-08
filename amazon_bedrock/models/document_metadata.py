from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_s3_location import CustomS3Location, CustomS3LocationDict
from .document_access_control_entry import DocumentAccessControlEntry, DocumentAccessControlEntryDict
from .enums.type_document_metadata import TypeDocumentMetadataOrStr
from .metadata_attribute import MetadataAttribute, MetadataAttributeDict


class DocumentMetadata(SdkBaseModel):
    type_: TypeDocumentMetadataOrStr = Field(alias="type")
    """The type of the source source from which to add metadata."""

    inline_attributes: Optional[list[MetadataAttribute]] = Field(default=UNSET, alias="inlineAttributes")
    """An array of objects, each of which defines a metadata attribute to associate with the content to ingest. You
    define the attributes inline."""

    s3_location: Optional[CustomS3Location] = Field(default=UNSET, alias="s3Location")
    access_control_list: Optional[list[DocumentAccessControlEntry]] = Field(default=UNSET, alias="accessControlList")
    """Access control list for the document. Used when metadata type is IN_LINE_ATTRIBUTE."""


class DocumentMetadataDict(TypedDict):
    type_: TypeDocumentMetadataOrStr
    inline_attributes: NotRequired[list[MetadataAttributeDict]]
    s3_location: NotRequired[CustomS3LocationDict]
    access_control_list: NotRequired[list[DocumentAccessControlEntryDict]]
