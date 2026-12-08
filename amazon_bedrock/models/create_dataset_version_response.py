from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_create_dataset_version_response import StatusCreateDatasetVersionResponseOrStr


class CreateDatasetVersionResponse(SdkBaseModel):
    dataset_arn: str = Field(alias="datasetArn")
    """The Amazon Resource Name (ARN) of the dataset."""

    dataset_id: str = Field(alias="datasetId")
    """The unique identifier of the dataset."""

    status: StatusCreateDatasetVersionResponseOrStr
    """Always UPDATING immediately after this call. Poll GetDataset until status transitions to ACTIVE or
    UPDATE_FAILED."""

    dataset_version: str = Field(alias="datasetVersion")
    """The version number being created."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the version creation was initiated."""


class CreateDatasetVersionResponseDict(TypedDict):
    dataset_arn: str
    dataset_id: str
    status: StatusCreateDatasetVersionResponseOrStr
    dataset_version: str
    created_at: str
