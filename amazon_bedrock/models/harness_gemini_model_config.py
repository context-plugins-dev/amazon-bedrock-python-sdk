from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HarnessGeminiModelConfig(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """The Gemini model ID."""

    api_key_arn: str = Field(alias="apiKeyArn")
    """The ARN of your Gemini API key on AgentCore Identity."""

    max_tokens: Optional[int] = Field(default=UNSET, alias="maxTokens")
    """The maximum number of tokens to allow in the generated response per iteration."""

    temperature: Optional[float] = UNSET
    """The temperature to set when calling the model."""

    top_p: Optional[float] = Field(default=UNSET, alias="topP")
    """The topP set when calling the model."""

    top_k: Optional[int] = Field(default=UNSET, alias="topK")
    """The topK set when calling the model."""

    additional_params: Optional[dict[str, Any]] = Field(default=UNSET, alias="additionalParams")
    """Provider-specific parameters passed through to the Gemini model provider unchanged."""


class HarnessGeminiModelConfigDict(TypedDict):
    model_id: str
    api_key_arn: str
    max_tokens: NotRequired[int]
    temperature: NotRequired[float]
    top_p: NotRequired[float]
    top_k: NotRequired[int]
    additional_params: NotRequired[dict[str, Any]]
