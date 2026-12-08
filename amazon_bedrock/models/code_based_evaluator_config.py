from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lambda_evaluator_config import LambdaEvaluatorConfig, LambdaEvaluatorConfigDict


class CodeBasedEvaluatorConfig(SdkBaseModel):
    """Exactly one member is set."""

    lambda_config: Optional[LambdaEvaluatorConfig] = Field(default=UNSET, alias="lambdaConfig")


class CodeBasedEvaluatorConfigDict(TypedDict):
    lambda_config: NotRequired[LambdaEvaluatorConfigDict]
