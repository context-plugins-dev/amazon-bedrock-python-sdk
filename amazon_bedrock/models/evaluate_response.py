from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .evaluation_result_content import EvaluationResultContent, EvaluationResultContentDict


class EvaluateResponse(SdkBaseModel):
    evaluation_results: list[EvaluationResultContent] = Field(alias="evaluationResults")
    """The detailed evaluation results containing scores, explanations, and metadata. Includes the evaluator
    information, numerical or categorical ratings based on the evaluator's rating scale, and token usage statistics for
    the evaluation process."""


class EvaluateResponseDict(TypedDict):
    evaluation_results: list[EvaluationResultContentDict]
