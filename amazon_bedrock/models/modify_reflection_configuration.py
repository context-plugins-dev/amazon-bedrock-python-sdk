from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_reflection_configuration_input import (
    CustomReflectionConfigurationInput,
    CustomReflectionConfigurationInputDict,
)
from .episodic_reflection_configuration_input import (
    EpisodicReflectionConfigurationInput,
    EpisodicReflectionConfigurationInputDict,
)


class ModifyReflectionConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    episodic_reflection_configuration: Optional[EpisodicReflectionConfigurationInput] = Field(
        default=UNSET, alias="episodicReflectionConfiguration"
    )
    custom_reflection_configuration: Optional[CustomReflectionConfigurationInput] = Field(
        default=UNSET, alias="customReflectionConfiguration"
    )
    """Exactly one member is set."""


class ModifyReflectionConfigurationDict(TypedDict):
    episodic_reflection_configuration: NotRequired[EpisodicReflectionConfigurationInputDict]
    custom_reflection_configuration: NotRequired[CustomReflectionConfigurationInputDict]
