from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_sliding_window_configuration import (
    HarnessSlidingWindowConfiguration,
    HarnessSlidingWindowConfigurationDict,
)
from .harness_summarization_configuration import (
    HarnessSummarizationConfiguration,
    HarnessSummarizationConfigurationDict,
)


class HarnessTruncationStrategyConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    sliding_window: Optional[HarnessSlidingWindowConfiguration] = Field(default=UNSET, alias="slidingWindow")
    summarization: Optional[HarnessSummarizationConfiguration] = UNSET


class HarnessTruncationStrategyConfigurationDict(TypedDict):
    sliding_window: NotRequired[HarnessSlidingWindowConfigurationDict]
    summarization: NotRequired[HarnessSummarizationConfigurationDict]
