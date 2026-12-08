from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CodeInterpretersSessionsStopRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock AgentCore ignores the request, but does not return an error."""


class CodeInterpretersSessionsStopRequestDict(TypedDict):
    client_token: NotRequired[str]
