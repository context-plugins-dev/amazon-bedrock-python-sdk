from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .recommendation_evaluator_reference import RecommendationEvaluatorReference, RecommendationEvaluatorReferenceDict


class RecommendationEvaluationConfig(SdkBaseModel):
    evaluators: list[RecommendationEvaluatorReference]
    """The list of evaluators to use for assessing recommendation quality."""


class RecommendationEvaluationConfigDict(TypedDict):
    evaluators: list[RecommendationEvaluatorReferenceDict]
