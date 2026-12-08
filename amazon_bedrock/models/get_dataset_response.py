from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.draft_status_get_dataset_response import DraftStatusGetDatasetResponseOrStr
from .enums.schema_type_get_dataset_response import SchemaTypeGetDatasetResponseOrStr
from .enums.status_variant_mfzfgp import StatusVariantMfzfgpOrStr


class GetDatasetResponse(SdkBaseModel):
    dataset_arn: str = Field(alias="datasetArn")
    """The Amazon Resource Name (ARN) of the dataset."""

    dataset_id: str = Field(alias="datasetId")
    """The unique identifier of the dataset."""

    dataset_version: str = Field(alias="datasetVersion")
    """The resolved version: "DRAFT" (default) or the requested version number."""

    dataset_name: str = Field(alias="datasetName")
    """The name of the dataset."""

    description: Optional[str] = UNSET
    """The description of the dataset."""

    status: StatusVariantMfzfgpOrStr
    """The current status of the dataset."""

    draft_status: Optional[DraftStatusGetDatasetResponseOrStr] = Field(default=UNSET, alias="draftStatus")
    """Publish synchronization state. Only authoritative when status is ACTIVE. MODIFIED indicates DRAFT has unpublished
    changes. UNMODIFIED indicates DRAFT matches the latest published version."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """Populated when status is CREATE_FAILED, UPDATE_FAILED, or DELETE_FAILED. Describes the reason for the failure."""

    schema_type: SchemaTypeGetDatasetResponseOrStr = Field(alias="schemaType")
    """The schema type declared at create time. Immutable after creation."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """KMS key ARN used for server-side encryption on service Amazon S3 writes, if configured."""

    example_count: int = Field(alias="exampleCount")
    """The number of examples in the DRAFT."""

    download_url: Optional[str] = Field(default=UNSET, alias="downloadUrl")
    """Presigned Amazon S3 URL to download the consolidated dataset file for the resolved version. Expires after 5
    minutes. Omitted if the file does not yet exist."""

    download_url_expires_at: Optional[str] = Field(default=UNSET, alias="downloadUrlExpiresAt")
    """Expiry timestamp for the download URL."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the dataset was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the dataset was last updated."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags associated with the dataset."""


class GetDatasetResponseDict(TypedDict):
    dataset_arn: str
    dataset_id: str
    dataset_version: str
    dataset_name: str
    description: NotRequired[str]
    status: StatusVariantMfzfgpOrStr
    draft_status: NotRequired[DraftStatusGetDatasetResponseOrStr]
    failure_reason: NotRequired[str]
    schema_type: SchemaTypeGetDatasetResponseOrStr
    kms_key_arn: NotRequired[str]
    example_count: int
    download_url: NotRequired[str]
    download_url_expires_at: NotRequired[str]
    created_at: str
    updated_at: str
    tags: NotRequired[dict[str, str]]
