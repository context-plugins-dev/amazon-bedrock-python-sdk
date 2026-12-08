from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PromptsVersionsRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    """A description for the version of the prompt."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    tags: Optional[dict[str, str]] = UNSET
    """Any tags that you want to attach to the version of the prompt. For more information, see Tagging resources in
    Amazon Bedrock."""


class PromptsVersionsRequestDict(TypedDict):
    description: NotRequired[str]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
