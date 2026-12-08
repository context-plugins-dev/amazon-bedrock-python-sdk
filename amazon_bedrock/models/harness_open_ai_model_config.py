from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.api_format_harness_open_ai_model_config import ApiFormatHarnessOpenAiModelConfigOrStr


class HarnessOpenAiModelConfig(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """The OpenAI model ID."""

    api_key_arn: str = Field(alias="apiKeyArn")
    """The ARN of your OpenAI API key on AgentCore Identity."""

    api_base: Optional[str] = Field(default=UNSET, alias="apiBase")
    """Optional custom endpoint URL for an OpenAI-compatible endpoint."""

    max_tokens: Optional[int] = Field(default=UNSET, alias="maxTokens")
    """The maximum number of tokens to allow in the generated response per iteration."""

    temperature: Optional[float] = UNSET
    """The temperature to set when calling the model."""

    top_p: Optional[float] = Field(default=UNSET, alias="topP")
    """The topP set when calling the model."""

    api_format: Optional[ApiFormatHarnessOpenAiModelConfigOrStr] = Field(default=UNSET, alias="apiFormat")
    """The API format to use when calling the OpenAI provider."""

    additional_params: Optional[dict[str, Any]] = Field(default=UNSET, alias="additionalParams")
    """Provider-specific parameters passed through to the model provider unchanged."""


class HarnessOpenAiModelConfigDict(TypedDict):
    model_id: str
    api_key_arn: str
    api_base: NotRequired[str]
    max_tokens: NotRequired[int]
    temperature: NotRequired[float]
    top_p: NotRequired[float]
    api_format: NotRequired[ApiFormatHarnessOpenAiModelConfigOrStr]
    additional_params: NotRequired[dict[str, Any]]
