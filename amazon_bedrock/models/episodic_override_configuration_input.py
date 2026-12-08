from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .episodic_override_consolidation_configuration_input import (
    EpisodicOverrideConsolidationConfigurationInput,
    EpisodicOverrideConsolidationConfigurationInputDict,
)
from .episodic_override_extraction_configuration_input import (
    EpisodicOverrideExtractionConfigurationInput,
    EpisodicOverrideExtractionConfigurationInputDict,
)
from .episodic_override_reflection_configuration_input import (
    EpisodicOverrideReflectionConfigurationInput,
    EpisodicOverrideReflectionConfigurationInputDict,
)


class EpisodicOverrideConfigurationInput(SdkBaseModel):
    extraction: Optional[EpisodicOverrideExtractionConfigurationInput] = UNSET
    consolidation: Optional[EpisodicOverrideConsolidationConfigurationInput] = UNSET
    reflection: Optional[EpisodicOverrideReflectionConfigurationInput] = UNSET


class EpisodicOverrideConfigurationInputDict(TypedDict):
    extraction: NotRequired[EpisodicOverrideExtractionConfigurationInputDict]
    consolidation: NotRequired[EpisodicOverrideConsolidationConfigurationInputDict]
    reflection: NotRequired[EpisodicOverrideReflectionConfigurationInputDict]
