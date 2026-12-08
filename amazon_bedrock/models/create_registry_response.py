from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateRegistryResponse(SdkBaseModel):
    registry_arn: str = Field(alias="registryArn")
    """The Amazon Resource Name (ARN) of the created registry."""


class CreateRegistryResponseDict(TypedDict):
    registry_arn: str
