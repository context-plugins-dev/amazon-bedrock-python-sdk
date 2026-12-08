from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .async_invoke_output_data_config import AsyncInvokeOutputDataConfig, AsyncInvokeOutputDataConfigDict
from .bedrock_runtime_tag import BedrockRuntimeTag, BedrockRuntimeTagDict


class AsyncInvokeRequest(SdkBaseModel):
    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """Specify idempotency token to ensure that requests are not duplicated."""

    model_id: str = Field(alias="modelId")
    """The model to invoke."""

    model_input: dict[str, Any] = Field(alias="modelInput")
    """Input to send to the model."""

    output_data_config: AsyncInvokeOutputDataConfig = Field(alias="outputDataConfig")
    """Exactly one member is set."""

    tags: Optional[list[BedrockRuntimeTag]] = UNSET
    """Tags to apply to the invocation."""


class AsyncInvokeRequestDict(TypedDict):
    client_request_token: NotRequired[str]
    model_id: str
    model_input: dict[str, Any]
    output_data_config: AsyncInvokeOutputDataConfigDict
    tags: NotRequired[list[BedrockRuntimeTagDict]]
