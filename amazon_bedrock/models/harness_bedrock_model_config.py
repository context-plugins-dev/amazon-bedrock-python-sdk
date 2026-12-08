from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.api_format import ApiFormatOrStr


class HarnessBedrockModelConfig(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """The Bedrock model ID."""

    max_tokens: Optional[int] = Field(default=UNSET, alias="maxTokens")
    """The maximum number of tokens to allow in the generated response per iteration."""

    temperature: Optional[float] = UNSET
    """The temperature to set when calling the model."""

    top_p: Optional[float] = Field(default=UNSET, alias="topP")
    """The topP set when calling the model."""

    api_format: Optional[ApiFormatOrStr] = Field(default=UNSET, alias="apiFormat")
    """The API format to use when calling the Bedrock provider."""

    additional_params: Optional[dict[str, Any]] = Field(default=UNSET, alias="additionalParams")
    """Provider-specific parameters passed through to the model provider unchanged."""


class HarnessBedrockModelConfigDict(TypedDict):
    model_id: str
    max_tokens: NotRequired[int]
    temperature: NotRequired[float]
    top_p: NotRequired[float]
    api_format: NotRequired[ApiFormatOrStr]
    additional_params: NotRequired[dict[str, Any]]
