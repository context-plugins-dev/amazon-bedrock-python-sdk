from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_variant_mfzfgp import StatusVariantMfzfgpOrStr


class AddDatasetExamplesResponse(SdkBaseModel):
    dataset_arn: str = Field(alias="datasetArn")
    """The Amazon Resource Name (ARN) of the dataset."""

    dataset_id: str = Field(alias="datasetId")
    """The unique identifier of the dataset."""

    status: StatusVariantMfzfgpOrStr
    """The current status of the dataset."""

    added_count: int = Field(alias="addedCount")
    """The number of examples added."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the examples were added."""

    example_ids: list[str] = Field(alias="exampleIds")
    """IDs of all added examples (auto-generated UUIDs)."""


class AddDatasetExamplesResponseDict(TypedDict):
    dataset_arn: str
    dataset_id: str
    status: StatusVariantMfzfgpOrStr
    added_count: int
    updated_at: str
    example_ids: list[str]
