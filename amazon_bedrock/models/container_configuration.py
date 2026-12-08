from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ContainerConfiguration(SdkBaseModel):
    container_uri: str = Field(alias="containerUri")
    """The ECR URI of the container."""


class ContainerConfigurationDict(TypedDict):
    container_uri: str
