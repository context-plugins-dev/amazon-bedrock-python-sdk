from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FlowsVersionsRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    """A description of the version of the flow."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""


class FlowsVersionsRequestDict(TypedDict):
    description: NotRequired[str]
    client_token: NotRequired[str]
