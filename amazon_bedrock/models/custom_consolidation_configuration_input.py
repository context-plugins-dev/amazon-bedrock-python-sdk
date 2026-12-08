from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .episodic_override_consolidation_configuration_input import (
    EpisodicOverrideConsolidationConfigurationInput,
    EpisodicOverrideConsolidationConfigurationInputDict,
)
from .semantic_override_consolidation_configuration_input import (
    SemanticOverrideConsolidationConfigurationInput,
    SemanticOverrideConsolidationConfigurationInputDict,
)
from .summary_override_consolidation_configuration_input import (
    SummaryOverrideConsolidationConfigurationInput,
    SummaryOverrideConsolidationConfigurationInputDict,
)
from .user_preference_override_consolidation_configuration_input import (
    UserPreferenceOverrideConsolidationConfigurationInput,
    UserPreferenceOverrideConsolidationConfigurationInputDict,
)


class CustomConsolidationConfigurationInput(SdkBaseModel):
    """Exactly one member is set."""

    semantic_consolidation_override: Optional[SemanticOverrideConsolidationConfigurationInput] = Field(
        default=UNSET, alias="semanticConsolidationOverride"
    )
    summary_consolidation_override: Optional[SummaryOverrideConsolidationConfigurationInput] = Field(
        default=UNSET, alias="summaryConsolidationOverride"
    )
    user_preference_consolidation_override: Optional[UserPreferenceOverrideConsolidationConfigurationInput] = Field(
        default=UNSET, alias="userPreferenceConsolidationOverride"
    )
    episodic_consolidation_override: Optional[EpisodicOverrideConsolidationConfigurationInput] = Field(
        default=UNSET, alias="episodicConsolidationOverride"
    )


class CustomConsolidationConfigurationInputDict(TypedDict):
    semantic_consolidation_override: NotRequired[SemanticOverrideConsolidationConfigurationInputDict]
    summary_consolidation_override: NotRequired[SummaryOverrideConsolidationConfigurationInputDict]
    user_preference_consolidation_override: NotRequired[UserPreferenceOverrideConsolidationConfigurationInputDict]
    episodic_consolidation_override: NotRequired[EpisodicOverrideConsolidationConfigurationInputDict]
