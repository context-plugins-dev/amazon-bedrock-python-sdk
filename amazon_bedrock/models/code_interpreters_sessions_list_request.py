from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_code_interpreters_sessions_list_request import StatusCodeInterpretersSessionsListRequestOrStr


class CodeInterpretersSessionsListRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call. The default value is 10. Valid values range from 1 to
    100. To retrieve the remaining results, make another call with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results. If not specified, Amazon Bedrock AgentCore returns the first page of results."""

    status: Optional[StatusCodeInterpretersSessionsListRequestOrStr] = UNSET
    """The status of the code interpreter sessions to list. Valid values include ACTIVE, STOPPING, and STOPPED. If not
    specified, sessions with any status are returned."""


class CodeInterpretersSessionsListRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    status: NotRequired[StatusCodeInterpretersSessionsListRequestOrStr]
