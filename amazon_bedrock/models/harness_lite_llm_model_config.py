from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HarnessLiteLlmModelConfig(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """The LiteLLM model identifier (e.g., "anthropic/claude-3-sonnet")."""

    api_key_arn: Optional[str] = Field(default=UNSET, alias="apiKeyArn")
    """The ARN of the API key in AgentCore Identity for authenticating with the model provider."""

    api_base: Optional[str] = Field(default=UNSET, alias="apiBase")
    """The base URL for the model provider's API endpoint."""

    max_tokens: Optional[int] = Field(default=UNSET, alias="maxTokens")
    """The maximum number of tokens to allow in the generated response per iteration."""

    temperature: Optional[float] = UNSET
    """The temperature to set when calling the model."""

    top_p: Optional[float] = Field(default=UNSET, alias="topP")
    """The topP set when calling the model."""

    additional_params: Optional[dict[str, Any]] = Field(default=UNSET, alias="additionalParams")
    """Provider-specific parameters passed through to the model provider unchanged."""


class HarnessLiteLlmModelConfigDict(TypedDict):
    model_id: str
    api_key_arn: NotRequired[str]
    api_base: NotRequired[str]
    max_tokens: NotRequired[int]
    temperature: NotRequired[float]
    top_p: NotRequired[float]
    additional_params: NotRequired[dict[str, Any]]
