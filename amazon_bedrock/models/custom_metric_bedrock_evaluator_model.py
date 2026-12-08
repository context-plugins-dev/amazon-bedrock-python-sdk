from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CustomMetricBedrockEvaluatorModel(SdkBaseModel):
    model_identifier: str = Field(alias="modelIdentifier")
    """The Amazon Resource Name (ARN) of the evaluator model for custom metrics. For a list of supported evaluator
    models, see Evaluate model performance using another LLM as a judge and Evaluate the performance of RAG sources
    using Amazon Bedrock evaluations."""


class CustomMetricBedrockEvaluatorModelDict(TypedDict):
    model_identifier: str
