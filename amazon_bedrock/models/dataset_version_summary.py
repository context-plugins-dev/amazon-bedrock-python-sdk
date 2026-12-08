from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DatasetVersionSummary(SdkBaseModel):
    dataset_version: str = Field(alias="datasetVersion")
    """The version number of this published snapshot."""

    example_count: int = Field(alias="exampleCount")
    """The number of examples in this version."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when this version was published."""


class DatasetVersionSummaryDict(TypedDict):
    dataset_version: str
    example_count: int
    created_at: str
