from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PromptRouterTargetModel(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """The target model's ARN."""


class PromptRouterTargetModelDict(TypedDict):
    model_arn: str
