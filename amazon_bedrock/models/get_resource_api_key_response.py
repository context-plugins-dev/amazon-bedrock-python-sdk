from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetResourceApiKeyResponse(SdkBaseModel):
    api_key: str = Field(alias="apiKey")
    """The API key associated with the resource requested."""


class GetResourceApiKeyResponseDict(TypedDict):
    api_key: str
