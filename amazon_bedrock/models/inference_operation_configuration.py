from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model_entry import ModelEntry, ModelEntryDict


class InferenceOperationConfiguration(SdkBaseModel):
    path: str
    """The request path for this operation (for example, /v1/messages or /v1/responses)."""

    provider_path: Optional[str] = Field(default=UNSET, alias="providerPath")
    """The provider path to forward requests to, if it differs from the request path. For example,
    /anthropic/v1/messages when the provider expects a different path than the client-facing /v1/messages."""

    models: Optional[list[ModelEntry]] = UNSET
    """The list of models supported for this operation."""


class InferenceOperationConfigurationDict(TypedDict):
    path: str
    provider_path: NotRequired[str]
    models: NotRequired[list[ModelEntryDict]]
