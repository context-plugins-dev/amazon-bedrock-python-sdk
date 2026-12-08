from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bedrock_agentcore_control_filter_value import (
    BedrockAgentcoreControlFilterValue,
    BedrockAgentcoreControlFilterValueDict,
)
from .enums.operator_amazon_bedrock_online_evaluation_configs_api import (
    OperatorAmazonBedrockOnlineEvaluationConfigsApiOrStr,
)


class Filter(SdkBaseModel):
    key: str
    """The key or field name to filter on within the agent trace data."""

    operator: OperatorAmazonBedrockOnlineEvaluationConfigsApiOrStr
    """The comparison operator to use for filtering."""

    value: BedrockAgentcoreControlFilterValue
    """Exactly one member is set."""


class FilterDict(TypedDict):
    key: str
    operator: OperatorAmazonBedrockOnlineEvaluationConfigsApiOrStr
    value: BedrockAgentcoreControlFilterValueDict
