from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .custom_metric_bedrock_evaluator_model import (
    CustomMetricBedrockEvaluatorModel,
    CustomMetricBedrockEvaluatorModelDict,
)


class CustomMetricEvaluatorModelConfig(SdkBaseModel):
    bedrock_evaluator_models: list[CustomMetricBedrockEvaluatorModel] = Field(alias="bedrockEvaluatorModels")
    """Defines the model you want to evaluate custom metrics in an Amazon Bedrock evaluation job."""


class CustomMetricEvaluatorModelConfigDict(TypedDict):
    bedrock_evaluator_models: list[CustomMetricBedrockEvaluatorModelDict]
