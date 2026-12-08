from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .foundation_model_summary import FoundationModelSummary, FoundationModelSummaryDict


class ListFoundationModelsResponse(SdkBaseModel):
    model_summaries: Optional[list[FoundationModelSummary]] = Field(default=UNSET, alias="modelSummaries")
    """A list of Amazon Bedrock foundation models."""


class ListFoundationModelsResponseDict(TypedDict):
    model_summaries: NotRequired[list[FoundationModelSummaryDict]]
