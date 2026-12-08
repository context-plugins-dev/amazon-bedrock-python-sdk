from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .episodic_consolidation_override import EpisodicConsolidationOverride, EpisodicConsolidationOverrideDict
from .semantic_consolidation_override import SemanticConsolidationOverride, SemanticConsolidationOverrideDict
from .summary_consolidation_override import SummaryConsolidationOverride, SummaryConsolidationOverrideDict
from .user_preference_consolidation_override import (
    UserPreferenceConsolidationOverride,
    UserPreferenceConsolidationOverrideDict,
)


class CustomConsolidationConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    semantic_consolidation_override: Optional[SemanticConsolidationOverride] = Field(
        default=UNSET, alias="semanticConsolidationOverride"
    )
    summary_consolidation_override: Optional[SummaryConsolidationOverride] = Field(
        default=UNSET, alias="summaryConsolidationOverride"
    )
    user_preference_consolidation_override: Optional[UserPreferenceConsolidationOverride] = Field(
        default=UNSET, alias="userPreferenceConsolidationOverride"
    )
    episodic_consolidation_override: Optional[EpisodicConsolidationOverride] = Field(
        default=UNSET, alias="episodicConsolidationOverride"
    )


class CustomConsolidationConfigurationDict(TypedDict):
    semantic_consolidation_override: NotRequired[SemanticConsolidationOverrideDict]
    summary_consolidation_override: NotRequired[SummaryConsolidationOverrideDict]
    user_preference_consolidation_override: NotRequired[UserPreferenceConsolidationOverrideDict]
    episodic_consolidation_override: NotRequired[EpisodicConsolidationOverrideDict]
