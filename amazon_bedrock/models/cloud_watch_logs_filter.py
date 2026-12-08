from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.operator_amazon_bedrock_online_evaluation_configs_api import (
    OperatorAmazonBedrockOnlineEvaluationConfigsApiOrStr,
)
from .filter_value import FilterValue, FilterValueDict


class CloudWatchLogsFilter(SdkBaseModel):
    key: str
    """The key or field name to filter on within the agent trace data."""

    operator: OperatorAmazonBedrockOnlineEvaluationConfigsApiOrStr
    """The comparison operator to use for filtering."""

    value: FilterValue
    """Exactly one member is set."""


class CloudWatchLogsFilterDict(TypedDict):
    key: str
    operator: OperatorAmazonBedrockOnlineEvaluationConfigsApiOrStr
    value: FilterValueDict
