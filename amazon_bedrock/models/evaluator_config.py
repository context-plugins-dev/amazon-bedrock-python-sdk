from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_based_evaluator_config import CodeBasedEvaluatorConfig, CodeBasedEvaluatorConfigDict
from .derived_evaluator_config import DerivedEvaluatorConfig, DerivedEvaluatorConfigDict
from .llm_as_a_judge_evaluator_config import LlmAsAJudgeEvaluatorConfig, LlmAsAJudgeEvaluatorConfigDict


class EvaluatorConfig(SdkBaseModel):
    """Exactly one member is set."""

    llm_as_a_judge: Optional[LlmAsAJudgeEvaluatorConfig] = Field(default=UNSET, alias="llmAsAJudge")
    code_based: Optional[CodeBasedEvaluatorConfig] = Field(default=UNSET, alias="codeBased")
    """Exactly one member is set."""

    derived: Optional[DerivedEvaluatorConfig] = UNSET


class EvaluatorConfigDict(TypedDict):
    llm_as_a_judge: NotRequired[LlmAsAJudgeEvaluatorConfigDict]
    code_based: NotRequired[CodeBasedEvaluatorConfigDict]
    derived: NotRequired[DerivedEvaluatorConfigDict]
