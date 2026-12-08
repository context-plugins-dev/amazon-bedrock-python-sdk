from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .semantic_override_consolidation_configuration_input import (
    SemanticOverrideConsolidationConfigurationInput,
    SemanticOverrideConsolidationConfigurationInputDict,
)
from .semantic_override_extraction_configuration_input import (
    SemanticOverrideExtractionConfigurationInput,
    SemanticOverrideExtractionConfigurationInputDict,
)


class SemanticOverrideConfigurationInput(SdkBaseModel):
    extraction: Optional[SemanticOverrideExtractionConfigurationInput] = UNSET
    consolidation: Optional[SemanticOverrideConsolidationConfigurationInput] = UNSET


class SemanticOverrideConfigurationInputDict(TypedDict):
    extraction: NotRequired[SemanticOverrideExtractionConfigurationInputDict]
    consolidation: NotRequired[SemanticOverrideConsolidationConfigurationInputDict]
