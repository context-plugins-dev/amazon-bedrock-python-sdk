from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IngestionJobStatistics(SdkBaseModel):
    number_of_documents_scanned: Optional[str] = Field(default=UNSET, alias="numberOfDocumentsScanned")
    """The total number of source documents that were scanned. Includes new, updated, and unchanged documents."""

    number_of_metadata_documents_scanned: Optional[str] = Field(default=UNSET, alias="numberOfMetadataDocumentsScanned")
    """The total number of metadata files that were scanned. Includes new, updated, and unchanged files."""

    number_of_new_documents_indexed: Optional[str] = Field(default=UNSET, alias="numberOfNewDocumentsIndexed")
    """The number of new source documents in the data source that were successfully indexed."""

    number_of_modified_documents_indexed: Optional[str] = Field(default=UNSET, alias="numberOfModifiedDocumentsIndexed")
    """The number of modified source documents in the data source that were successfully indexed."""

    number_of_metadata_documents_modified: Optional[str] = Field(
        default=UNSET, alias="numberOfMetadataDocumentsModified"
    )
    """The number of metadata files that were updated or deleted."""

    number_of_documents_deleted: Optional[str] = Field(default=UNSET, alias="numberOfDocumentsDeleted")
    """The number of source documents that were deleted."""

    number_of_documents_failed: Optional[str] = Field(default=UNSET, alias="numberOfDocumentsFailed")
    """The number of source documents that failed to be ingested."""

    number_of_documents_skipped: Optional[str] = Field(default=UNSET, alias="numberOfDocumentsSkipped")
    """The number of source documents that were skipped during ingestion."""


class IngestionJobStatisticsDict(TypedDict):
    number_of_documents_scanned: NotRequired[str]
    number_of_metadata_documents_scanned: NotRequired[str]
    number_of_new_documents_indexed: NotRequired[str]
    number_of_modified_documents_indexed: NotRequired[str]
    number_of_metadata_documents_modified: NotRequired[str]
    number_of_documents_deleted: NotRequired[str]
    number_of_documents_failed: NotRequired[str]
    number_of_documents_skipped: NotRequired[str]
