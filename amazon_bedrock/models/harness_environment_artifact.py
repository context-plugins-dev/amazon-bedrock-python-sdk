from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_configuration import ContainerConfiguration, ContainerConfigurationDict


class HarnessEnvironmentArtifact(SdkBaseModel):
    """Exactly one member is set."""

    container_configuration: Optional[ContainerConfiguration] = Field(default=UNSET, alias="containerConfiguration")


class HarnessEnvironmentArtifactDict(TypedDict):
    container_configuration: NotRequired[ContainerConfigurationDict]
