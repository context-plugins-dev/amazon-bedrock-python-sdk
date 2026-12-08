from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .text_inference_config import TextInferenceConfig, TextInferenceConfigDict


class KbInferenceConfig(SdkBaseModel):
    text_inference_config: Optional[TextInferenceConfig] = Field(default=UNSET, alias="textInferenceConfig")


class KbInferenceConfigDict(TypedDict):
    text_inference_config: NotRequired[TextInferenceConfigDict]
