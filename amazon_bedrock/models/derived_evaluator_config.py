from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .bedrock_agentcore_control_evaluator_model_config import (
    BedrockAgentcoreControlEvaluatorModelConfig,
    BedrockAgentcoreControlEvaluatorModelConfigDict,
)


class DerivedEvaluatorConfig(SdkBaseModel):
    base_evaluator_id: str = Field(alias="baseEvaluatorId")
    """The identifier of the base evaluator whose logic to run (a Builtin.* or ThirdParty.* evaluator)."""

    model_config_value: BedrockAgentcoreControlEvaluatorModelConfig = Field(alias="modelConfig")
    """Exactly one member is set."""


class DerivedEvaluatorConfigDict(TypedDict):
    base_evaluator_id: str
    model_config_value: BedrockAgentcoreControlEvaluatorModelConfigDict
