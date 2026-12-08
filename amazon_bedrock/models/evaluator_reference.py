from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluatorReference(SdkBaseModel):
    """Exactly one member is set."""

    evaluator_id: Optional[str] = Field(default=UNSET, alias="evaluatorId")
    """The unique identifier of the evaluator. Can reference builtin evaluators (e.g., Builtin.Helpfulness) or custom
    evaluators."""


class EvaluatorReferenceDict(TypedDict):
    evaluator_id: NotRequired[str]
