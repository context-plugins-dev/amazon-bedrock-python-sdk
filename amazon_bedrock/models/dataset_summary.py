from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.draft_status import DraftStatusOrStr
from .enums.schema_type import SchemaTypeOrStr
from .enums.status_variant_mfzfgp import StatusVariantMfzfgpOrStr


class DatasetSummary(SdkBaseModel):
    dataset_arn: str = Field(alias="datasetArn")
    """The Amazon Resource Name (ARN) of the dataset."""

    dataset_id: str = Field(alias="datasetId")
    """The unique identifier of the dataset."""

    dataset_name: str = Field(alias="datasetName")
    """The name of the dataset."""

    description: Optional[str] = UNSET
    """The description of the dataset."""

    status: StatusVariantMfzfgpOrStr
    """The current status of the dataset."""

    draft_status: Optional[DraftStatusOrStr] = Field(default=UNSET, alias="draftStatus")
    """Publish synchronization state. Only authoritative when status is ACTIVE."""

    schema_type: SchemaTypeOrStr = Field(alias="schemaType")
    """The schema type of the dataset."""

    example_count: int = Field(alias="exampleCount")
    """The number of examples in the dataset."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the dataset was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the dataset was last updated."""


class DatasetSummaryDict(TypedDict):
    dataset_arn: str
    dataset_id: str
    dataset_name: str
    description: NotRequired[str]
    status: StatusVariantMfzfgpOrStr
    draft_status: NotRequired[DraftStatusOrStr]
    schema_type: SchemaTypeOrStr
    example_count: int
    created_at: str
    updated_at: str
