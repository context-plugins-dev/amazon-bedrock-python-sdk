from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_delete_dataset_response import StatusDeleteDatasetResponseOrStr


class DeleteDatasetResponse(SdkBaseModel):
    dataset_arn: str = Field(alias="datasetArn")
    """The Amazon Resource Name (ARN) of the dataset."""

    dataset_id: str = Field(alias="datasetId")
    """The unique identifier of the dataset."""

    status: StatusDeleteDatasetResponseOrStr
    """The current status of the dataset after the delete request."""

    dataset_version: str = Field(alias="datasetVersion")
    """The version that was deleted."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the delete was initiated."""


class DeleteDatasetResponseDict(TypedDict):
    dataset_arn: str
    dataset_id: str
    status: StatusDeleteDatasetResponseOrStr
    dataset_version: str
    updated_at: str
