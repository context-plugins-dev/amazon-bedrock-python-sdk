from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .episodic_override_configuration_input import (
    EpisodicOverrideConfigurationInput,
    EpisodicOverrideConfigurationInputDict,
)
from .self_managed_configuration_input import SelfManagedConfigurationInput, SelfManagedConfigurationInputDict
from .semantic_override_configuration_input import (
    SemanticOverrideConfigurationInput,
    SemanticOverrideConfigurationInputDict,
)
from .summary_override_configuration_input import (
    SummaryOverrideConfigurationInput,
    SummaryOverrideConfigurationInputDict,
)
from .user_preference_override_configuration_input import (
    UserPreferenceOverrideConfigurationInput,
    UserPreferenceOverrideConfigurationInputDict,
)


class CustomConfigurationInput(SdkBaseModel):
    """Exactly one member is set."""

    semantic_override: Optional[SemanticOverrideConfigurationInput] = Field(default=UNSET, alias="semanticOverride")
    summary_override: Optional[SummaryOverrideConfigurationInput] = Field(default=UNSET, alias="summaryOverride")
    user_preference_override: Optional[UserPreferenceOverrideConfigurationInput] = Field(
        default=UNSET, alias="userPreferenceOverride"
    )
    episodic_override: Optional[EpisodicOverrideConfigurationInput] = Field(default=UNSET, alias="episodicOverride")
    self_managed_configuration: Optional[SelfManagedConfigurationInput] = Field(
        default=UNSET, alias="selfManagedConfiguration"
    )


class CustomConfigurationInputDict(TypedDict):
    semantic_override: NotRequired[SemanticOverrideConfigurationInputDict]
    summary_override: NotRequired[SummaryOverrideConfigurationInputDict]
    user_preference_override: NotRequired[UserPreferenceOverrideConfigurationInputDict]
    episodic_override: NotRequired[EpisodicOverrideConfigurationInputDict]
    self_managed_configuration: NotRequired[SelfManagedConfigurationInputDict]
