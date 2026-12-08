from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreControlMetadataConfiguration(SdkBaseModel):
    allowed_request_headers: Optional[list[str]] = Field(default=UNSET, alias="allowedRequestHeaders")
    """A list of HTTP headers that are allowed to be propagated from incoming client requests to the target."""

    allowed_query_parameters: Optional[list[str]] = Field(default=UNSET, alias="allowedQueryParameters")
    """A list of URL query parameters that are allowed to be propagated from incoming gateway URL to the target."""

    allowed_response_headers: Optional[list[str]] = Field(default=UNSET, alias="allowedResponseHeaders")
    """A list of HTTP headers that are allowed to be propagated from the target response back to the client."""


class BedrockAgentcoreControlMetadataConfigurationDict(TypedDict):
    allowed_request_headers: NotRequired[list[str]]
    allowed_query_parameters: NotRequired[list[str]]
    allowed_response_headers: NotRequired[list[str]]
