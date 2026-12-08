from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .episodic_override_extraction_configuration_input import (
    EpisodicOverrideExtractionConfigurationInput,
    EpisodicOverrideExtractionConfigurationInputDict,
)
from .semantic_override_extraction_configuration_input import (
    SemanticOverrideExtractionConfigurationInput,
    SemanticOverrideExtractionConfigurationInputDict,
)
from .user_preference_override_extraction_configuration_input import (
    UserPreferenceOverrideExtractionConfigurationInput,
    UserPreferenceOverrideExtractionConfigurationInputDict,
)


class CustomExtractionConfigurationInput(SdkBaseModel):
    """Exactly one member is set."""

    semantic_extraction_override: Optional[SemanticOverrideExtractionConfigurationInput] = Field(
        default=UNSET, alias="semanticExtractionOverride"
    )
    user_preference_extraction_override: Optional[UserPreferenceOverrideExtractionConfigurationInput] = Field(
        default=UNSET, alias="userPreferenceExtractionOverride"
    )
    episodic_extraction_override: Optional[EpisodicOverrideExtractionConfigurationInput] = Field(
        default=UNSET, alias="episodicExtractionOverride"
    )


class CustomExtractionConfigurationInputDict(TypedDict):
    semantic_extraction_override: NotRequired[SemanticOverrideExtractionConfigurationInputDict]
    user_preference_extraction_override: NotRequired[UserPreferenceOverrideExtractionConfigurationInputDict]
    episodic_extraction_override: NotRequired[EpisodicOverrideExtractionConfigurationInputDict]
