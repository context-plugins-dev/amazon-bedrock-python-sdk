from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Evaluator(SdkBaseModel):
    evaluator_id: str = Field(alias="evaluatorId")
    """The unique identifier of the evaluator. Can reference built-in evaluators (e.g., Builtin.Helpfulness) or custom
    evaluators."""


class EvaluatorDict(TypedDict):
    evaluator_id: str
