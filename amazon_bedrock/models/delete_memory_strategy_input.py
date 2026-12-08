from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteMemoryStrategyInput(SdkBaseModel):
    memory_strategy_id: str = Field(alias="memoryStrategyId")
    """The unique identifier of the memory strategy to delete."""


class DeleteMemoryStrategyInputDict(TypedDict):
    memory_strategy_id: str
