from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_variant_mfzfgp import StatusVariantMfzfgpOrStr


class UpdateDatasetExamplesResponse(SdkBaseModel):
    dataset_arn: str = Field(alias="datasetArn")
    """The Amazon Resource Name (ARN) of the dataset."""

    dataset_id: str = Field(alias="datasetId")
    """The unique identifier of the dataset."""

    status: StatusVariantMfzfgpOrStr
    """The current status of the dataset."""

    updated_count: int = Field(alias="updatedCount")
    """The number of examples updated."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the examples were updated."""


class UpdateDatasetExamplesResponseDict(TypedDict):
    dataset_arn: str
    dataset_id: str
    status: StatusVariantMfzfgpOrStr
    updated_count: int
    updated_at: str
