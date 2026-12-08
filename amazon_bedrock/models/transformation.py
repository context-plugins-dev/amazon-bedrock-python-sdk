from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .transformation_function import TransformationFunction, TransformationFunctionDict


class Transformation(SdkBaseModel):
    transformation_function: TransformationFunction = Field(alias="transformationFunction")
    step_to_apply: Literal["POST_CHUNKING"] = Field(default="POST_CHUNKING", alias="stepToApply")
    """When the service applies the transformation."""


class TransformationDict(TypedDict):
    transformation_function: TransformationFunctionDict
    step_to_apply: Literal["POST_CHUNKING"]
