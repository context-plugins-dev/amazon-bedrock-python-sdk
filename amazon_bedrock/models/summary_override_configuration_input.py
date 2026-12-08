from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .summary_override_consolidation_configuration_input import (
    SummaryOverrideConsolidationConfigurationInput,
    SummaryOverrideConsolidationConfigurationInputDict,
)


class SummaryOverrideConfigurationInput(SdkBaseModel):
    consolidation: Optional[SummaryOverrideConsolidationConfigurationInput] = UNSET


class SummaryOverrideConfigurationInputDict(TypedDict):
    consolidation: NotRequired[SummaryOverrideConsolidationConfigurationInputDict]
