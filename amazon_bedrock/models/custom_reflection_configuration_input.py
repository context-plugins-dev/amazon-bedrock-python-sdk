from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .episodic_override_reflection_configuration_input import (
    EpisodicOverrideReflectionConfigurationInput,
    EpisodicOverrideReflectionConfigurationInputDict,
)


class CustomReflectionConfigurationInput(SdkBaseModel):
    """Exactly one member is set."""

    episodic_reflection_override: Optional[EpisodicOverrideReflectionConfigurationInput] = Field(
        default=UNSET, alias="episodicReflectionOverride"
    )


class CustomReflectionConfigurationInputDict(TypedDict):
    episodic_reflection_override: NotRequired[EpisodicOverrideReflectionConfigurationInputDict]
