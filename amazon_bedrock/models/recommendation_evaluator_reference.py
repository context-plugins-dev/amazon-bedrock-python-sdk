from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RecommendationEvaluatorReference(SdkBaseModel):
    evaluator_arn: str = Field(alias="evaluatorArn")
    """The Amazon Resource Name (ARN) of the evaluator."""


class RecommendationEvaluatorReferenceDict(TypedDict):
    evaluator_arn: str
