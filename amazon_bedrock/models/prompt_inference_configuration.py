from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prompt_model_inference_configuration import (
    PromptModelInferenceConfiguration,
    PromptModelInferenceConfigurationDict,
)


class PromptInferenceConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[PromptModelInferenceConfiguration] = UNSET


class PromptInferenceConfigurationDict(TypedDict):
    text: NotRequired[PromptModelInferenceConfigurationDict]
