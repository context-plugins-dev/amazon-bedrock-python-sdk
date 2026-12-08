from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BrowserProfilesRequest(SdkBaseModel):
    name: str
    """The name of the browser profile. The name must be unique within your account and can contain alphanumeric
    characters and underscores."""

    description: Optional[str] = UNSET
    """A description of the browser profile. Use this field to describe the purpose or contents of the profile."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, Amazon Bedrock AgentCore ignores the request but does not return an error."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to assign to the browser profile. Tags enable you to categorize your resources in
    different ways, for example, by purpose, owner, or environment."""


class BrowserProfilesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
