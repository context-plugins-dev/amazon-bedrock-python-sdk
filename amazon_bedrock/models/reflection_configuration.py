from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_reflection_configuration import CustomReflectionConfiguration, CustomReflectionConfigurationDict
from .episodic_reflection_configuration import EpisodicReflectionConfiguration, EpisodicReflectionConfigurationDict


class ReflectionConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    custom_reflection_configuration: Optional[CustomReflectionConfiguration] = Field(
        default=UNSET, alias="customReflectionConfiguration"
    )
    """Exactly one member is set."""

    episodic_reflection_configuration: Optional[EpisodicReflectionConfiguration] = Field(
        default=UNSET, alias="episodicReflectionConfiguration"
    )


class ReflectionConfigurationDict(TypedDict):
    custom_reflection_configuration: NotRequired[CustomReflectionConfigurationDict]
    episodic_reflection_configuration: NotRequired[EpisodicReflectionConfigurationDict]
