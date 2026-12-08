from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .episodic_reflection_override import EpisodicReflectionOverride, EpisodicReflectionOverrideDict


class CustomReflectionConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    episodic_reflection_override: Optional[EpisodicReflectionOverride] = Field(
        default=UNSET, alias="episodicReflectionOverride"
    )


class CustomReflectionConfigurationDict(TypedDict):
    episodic_reflection_override: NotRequired[EpisodicReflectionOverrideDict]
