from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .online_evaluation_config_summary import OnlineEvaluationConfigSummary, OnlineEvaluationConfigSummaryDict


class ListOnlineEvaluationConfigsResponse(SdkBaseModel):
    online_evaluation_configs: list[OnlineEvaluationConfigSummary] = Field(alias="onlineEvaluationConfigs")
    """The list of online evaluation configuration summaries containing basic information about each configuration."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use in a subsequent request to retrieve the next page of results."""


class ListOnlineEvaluationConfigsResponseDict(TypedDict):
    online_evaluation_configs: list[OnlineEvaluationConfigSummaryDict]
    next_token: NotRequired[str]
