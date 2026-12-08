from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateDatasetResponse(SdkBaseModel):
    dataset_arn: str = Field(alias="datasetArn")
    """The Amazon Resource Name (ARN) of the updated dataset."""

    dataset_id: str = Field(alias="datasetId")
    """The unique identifier of the updated dataset."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the dataset was updated."""


class UpdateDatasetResponseDict(TypedDict):
    dataset_arn: str
    dataset_id: str
    updated_at: str
