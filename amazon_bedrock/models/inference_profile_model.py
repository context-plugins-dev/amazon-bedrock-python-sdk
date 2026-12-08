from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InferenceProfileModel(SdkBaseModel):
    model_arn: Optional[str] = Field(default=UNSET, alias="modelArn")
    """The Amazon Resource Name (ARN) of the model."""


class InferenceProfileModelDict(TypedDict):
    model_arn: NotRequired[str]
