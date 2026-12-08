from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delete_memory_strategy_input import DeleteMemoryStrategyInput, DeleteMemoryStrategyInputDict
from .memory_strategy_input import MemoryStrategyInput, MemoryStrategyInputDict
from .modify_memory_strategy_input import ModifyMemoryStrategyInput, ModifyMemoryStrategyInputDict


class ModifyMemoryStrategies(SdkBaseModel):
    add_memory_strategies: Optional[list[MemoryStrategyInput]] = Field(default=UNSET, alias="addMemoryStrategies")
    """The list of memory strategies to add."""

    modify_memory_strategies: Optional[list[ModifyMemoryStrategyInput]] = Field(
        default=UNSET, alias="modifyMemoryStrategies"
    )
    """The list of memory strategies to modify."""

    delete_memory_strategies: Optional[list[DeleteMemoryStrategyInput]] = Field(
        default=UNSET, alias="deleteMemoryStrategies"
    )
    """The list of memory strategies to delete."""


class ModifyMemoryStrategiesDict(TypedDict):
    add_memory_strategies: NotRequired[list[MemoryStrategyInputDict]]
    modify_memory_strategies: NotRequired[list[ModifyMemoryStrategyInputDict]]
    delete_memory_strategies: NotRequired[list[DeleteMemoryStrategyInputDict]]
