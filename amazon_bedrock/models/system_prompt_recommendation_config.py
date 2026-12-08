from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_traces_config import AgentTracesConfig, AgentTracesConfigDict
from .recommendation_evaluation_config import RecommendationEvaluationConfig, RecommendationEvaluationConfigDict
from .system_prompt_config import SystemPromptConfig, SystemPromptConfigDict


class SystemPromptRecommendationConfig(SdkBaseModel):
    system_prompt: SystemPromptConfig = Field(alias="systemPrompt")
    """Exactly one member is set."""

    agent_traces: AgentTracesConfig = Field(alias="agentTraces")
    """Exactly one member is set."""

    evaluation_config: Optional[RecommendationEvaluationConfig] = Field(default=UNSET, alias="evaluationConfig")


class SystemPromptRecommendationConfigDict(TypedDict):
    system_prompt: SystemPromptConfigDict
    agent_traces: AgentTracesConfigDict
    evaluation_config: NotRequired[RecommendationEvaluationConfigDict]
