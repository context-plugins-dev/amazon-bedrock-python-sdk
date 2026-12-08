from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GuardrailsRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    """A description of the guardrail version."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than once. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency in the Amazon S3 User Guide."""


class GuardrailsRequestDict(TypedDict):
    description: NotRequired[str]
    client_request_token: NotRequired[str]
