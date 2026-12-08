from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .mantle_foundation_model_model_configuration import (
    MantleFoundationModelModelConfiguration,
    MantleFoundationModelModelConfigurationDict,
)


class MantleFoundationModelConfiguration(SdkBaseModel):
    model_configuration: MantleFoundationModelModelConfiguration = Field(alias="modelConfiguration")


class MantleFoundationModelConfigurationDict(TypedDict):
    model_configuration: MantleFoundationModelModelConfigurationDict
