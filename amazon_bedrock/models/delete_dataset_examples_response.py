from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_variant_mfzfgp import StatusVariantMfzfgpOrStr


class DeleteDatasetExamplesResponse(SdkBaseModel):
    dataset_arn: str = Field(alias="datasetArn")
    """The Amazon Resource Name (ARN) of the dataset."""

    dataset_id: str = Field(alias="datasetId")
    """The unique identifier of the dataset."""

    status: StatusVariantMfzfgpOrStr
    """The current status of the dataset."""

    deleted_count: int = Field(alias="deletedCount")
    """The number of examples deleted."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the examples were deleted."""


class DeleteDatasetExamplesResponseDict(TypedDict):
    dataset_arn: str
    dataset_id: str
    status: StatusVariantMfzfgpOrStr
    deleted_count: int
    updated_at: str
