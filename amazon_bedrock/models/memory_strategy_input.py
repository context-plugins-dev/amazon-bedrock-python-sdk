from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_memory_strategy_input import CustomMemoryStrategyInput, CustomMemoryStrategyInputDict
from .episodic_memory_strategy_input import EpisodicMemoryStrategyInput, EpisodicMemoryStrategyInputDict
from .semantic_memory_strategy_input import SemanticMemoryStrategyInput, SemanticMemoryStrategyInputDict
from .summary_memory_strategy_input import SummaryMemoryStrategyInput, SummaryMemoryStrategyInputDict
from .user_preference_memory_strategy_input import (
    UserPreferenceMemoryStrategyInput,
    UserPreferenceMemoryStrategyInputDict,
)


class MemoryStrategyInput(SdkBaseModel):
    """Exactly one member is set."""

    semantic_memory_strategy: Optional[SemanticMemoryStrategyInput] = Field(
        default=UNSET, alias="semanticMemoryStrategy"
    )
    summary_memory_strategy: Optional[SummaryMemoryStrategyInput] = Field(default=UNSET, alias="summaryMemoryStrategy")
    user_preference_memory_strategy: Optional[UserPreferenceMemoryStrategyInput] = Field(
        default=UNSET, alias="userPreferenceMemoryStrategy"
    )
    custom_memory_strategy: Optional[CustomMemoryStrategyInput] = Field(default=UNSET, alias="customMemoryStrategy")
    episodic_memory_strategy: Optional[EpisodicMemoryStrategyInput] = Field(
        default=UNSET, alias="episodicMemoryStrategy"
    )


class MemoryStrategyInputDict(TypedDict):
    semantic_memory_strategy: NotRequired[SemanticMemoryStrategyInputDict]
    summary_memory_strategy: NotRequired[SummaryMemoryStrategyInputDict]
    user_preference_memory_strategy: NotRequired[UserPreferenceMemoryStrategyInputDict]
    custom_memory_strategy: NotRequired[CustomMemoryStrategyInputDict]
    episodic_memory_strategy: NotRequired[EpisodicMemoryStrategyInputDict]
