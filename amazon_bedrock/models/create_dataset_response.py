from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_amazon_bedrock_datasets_api import StatusAmazonBedrockDatasetsApiOrStr


class CreateDatasetResponse(SdkBaseModel):
    dataset_arn: str = Field(alias="datasetArn")
    """The Amazon Resource Name (ARN) of the created dataset."""

    dataset_id: str = Field(alias="datasetId")
    """The unique identifier of the created dataset."""

    status: StatusAmazonBedrockDatasetsApiOrStr
    """Always CREATING immediately after this call. Poll GetDataset until status transitions to ACTIVE or
    CREATE_FAILED."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the dataset was created."""


class CreateDatasetResponseDict(TypedDict):
    dataset_arn: str
    dataset_id: str
    status: StatusAmazonBedrockDatasetsApiOrStr
    created_at: str
