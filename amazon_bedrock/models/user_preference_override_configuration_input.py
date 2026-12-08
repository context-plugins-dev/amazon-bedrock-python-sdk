from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_preference_override_consolidation_configuration_input import (
    UserPreferenceOverrideConsolidationConfigurationInput,
    UserPreferenceOverrideConsolidationConfigurationInputDict,
)
from .user_preference_override_extraction_configuration_input import (
    UserPreferenceOverrideExtractionConfigurationInput,
    UserPreferenceOverrideExtractionConfigurationInputDict,
)


class UserPreferenceOverrideConfigurationInput(SdkBaseModel):
    extraction: Optional[UserPreferenceOverrideExtractionConfigurationInput] = UNSET
    consolidation: Optional[UserPreferenceOverrideConsolidationConfigurationInput] = UNSET


class UserPreferenceOverrideConfigurationInputDict(TypedDict):
    extraction: NotRequired[UserPreferenceOverrideExtractionConfigurationInputDict]
    consolidation: NotRequired[UserPreferenceOverrideConsolidationConfigurationInputDict]
