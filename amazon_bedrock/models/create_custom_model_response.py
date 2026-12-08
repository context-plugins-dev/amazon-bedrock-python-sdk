from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateCustomModelResponse(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """The Amazon Resource Name (ARN) of the new custom model."""


class CreateCustomModelResponseDict(TypedDict):
    model_arn: str
