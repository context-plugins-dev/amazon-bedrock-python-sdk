from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .intermediate_storage import IntermediateStorage, IntermediateStorageDict
from .transformation import Transformation, TransformationDict


class CustomTransformationConfiguration(SdkBaseModel):
    intermediate_storage: IntermediateStorage = Field(alias="intermediateStorage")
    transformations: list[Transformation]
    """A Lambda function that processes documents."""


class CustomTransformationConfigurationDict(TypedDict):
    intermediate_storage: IntermediateStorageDict
    transformations: list[TransformationDict]
