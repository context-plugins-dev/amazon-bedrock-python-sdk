from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.category_amazon_bedrock_evaluations_api import CategoryAmazonBedrockEvaluationsApiOrStr


class InsightsFailureSignal(SdkBaseModel):
    category: CategoryAmazonBedrockEvaluationsApiOrStr
    """The failure category classification for this signal."""

    evidence: str
    """The evidence supporting the failure detection."""

    confidence: float
    """The confidence score of the failure detection."""


class InsightsFailureSignalDict(TypedDict):
    category: CategoryAmazonBedrockEvaluationsApiOrStr
    evidence: str
    confidence: float
