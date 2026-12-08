from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.strategy import StrategyOrStr
from .harness_truncation_strategy_configuration import (
    HarnessTruncationStrategyConfiguration,
    HarnessTruncationStrategyConfigurationDict,
)


class HarnessTruncationConfiguration(SdkBaseModel):
    strategy: StrategyOrStr
    """The truncation strategy to use."""

    config: Optional[HarnessTruncationStrategyConfiguration] = UNSET
    """Exactly one member is set."""


class HarnessTruncationConfigurationDict(TypedDict):
    strategy: StrategyOrStr
    config: NotRequired[HarnessTruncationStrategyConfigurationDict]
