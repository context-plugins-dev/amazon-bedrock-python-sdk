from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .episodic_extraction_override import EpisodicExtractionOverride, EpisodicExtractionOverrideDict
from .semantic_extraction_override import SemanticExtractionOverride, SemanticExtractionOverrideDict
from .user_preference_extraction_override import UserPreferenceExtractionOverride, UserPreferenceExtractionOverrideDict


class CustomExtractionConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    semantic_extraction_override: Optional[SemanticExtractionOverride] = Field(
        default=UNSET, alias="semanticExtractionOverride"
    )
    user_preference_extraction_override: Optional[UserPreferenceExtractionOverride] = Field(
        default=UNSET, alias="userPreferenceExtractionOverride"
    )
    episodic_extraction_override: Optional[EpisodicExtractionOverride] = Field(
        default=UNSET, alias="episodicExtractionOverride"
    )


class CustomExtractionConfigurationDict(TypedDict):
    semantic_extraction_override: NotRequired[SemanticExtractionOverrideDict]
    user_preference_extraction_override: NotRequired[UserPreferenceExtractionOverrideDict]
    episodic_extraction_override: NotRequired[EpisodicExtractionOverrideDict]
