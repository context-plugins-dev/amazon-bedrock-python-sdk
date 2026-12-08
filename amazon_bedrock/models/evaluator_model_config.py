from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_evaluator_model import BedrockEvaluatorModel, BedrockEvaluatorModelDict


class EvaluatorModelConfig(SdkBaseModel):
    """Exactly one member is set."""

    bedrock_evaluator_models: Optional[list[BedrockEvaluatorModel]] = Field(
        default=UNSET, alias="bedrockEvaluatorModels"
    )
    """The evaluator model used in knowledge base evaluation job or in model evaluation job that use a model as judge.
    This model computes all evaluation related metrics."""


class EvaluatorModelConfigDict(TypedDict):
    bedrock_evaluator_models: NotRequired[list[BedrockEvaluatorModelDict]]
