from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_model_deployment_summary import CustomModelDeploymentSummary, CustomModelDeploymentSummaryDict


class ListCustomModelDeploymentsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. This value is null when there are no more results to return."""

    model_deployment_summaries: Optional[list[CustomModelDeploymentSummary]] = Field(
        default=UNSET, alias="modelDeploymentSummaries"
    )
    """A list of custom model deployment summaries."""


class ListCustomModelDeploymentsResponseDict(TypedDict):
    next_token: NotRequired[str]
    model_deployment_summaries: NotRequired[list[CustomModelDeploymentSummaryDict]]
