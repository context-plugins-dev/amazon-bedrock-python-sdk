from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_configuration import CodeConfiguration, CodeConfigurationDict
from .container_configuration import ContainerConfiguration, ContainerConfigurationDict


class AgentRuntimeArtifact(SdkBaseModel):
    """Exactly one member is set."""

    container_configuration: Optional[ContainerConfiguration] = Field(default=UNSET, alias="containerConfiguration")
    code_configuration: Optional[CodeConfiguration] = Field(default=UNSET, alias="codeConfiguration")


class AgentRuntimeArtifactDict(TypedDict):
    container_configuration: NotRequired[ContainerConfigurationDict]
    code_configuration: NotRequired[CodeConfigurationDict]
