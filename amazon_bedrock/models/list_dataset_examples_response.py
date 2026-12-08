from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDatasetExamplesResponse(SdkBaseModel):
    dataset_arn: str = Field(alias="datasetArn")
    """The Amazon Resource Name (ARN) of the dataset."""

    dataset_id: str = Field(alias="datasetId")
    """The unique identifier of the dataset."""

    dataset_version: str = Field(alias="datasetVersion")
    """The version returned."""

    examples: list[dict[str, Any]]
    """Paginated example content. Each element is a JSON object containing at least an exampleId field plus the
    schema-specific content fields."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next page of results, or null if there are no more results."""


class ListDatasetExamplesResponseDict(TypedDict):
    dataset_arn: str
    dataset_id: str
    dataset_version: str
    examples: list[dict[str, Any]]
    next_token: NotRequired[str]
