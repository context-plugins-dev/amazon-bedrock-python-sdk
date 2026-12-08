from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .content_body import ContentBody, ContentBodyDict
from .enums.confirmation_state import ConfirmationStateOrStr
from .enums.response_state import ResponseStateOrStr


class ApiResultModel(SdkBaseModel):
    action_group: str = Field(alias="actionGroup")
    """The action group that the API operation belongs to."""

    http_method: Optional[str] = Field(default=UNSET, alias="httpMethod")
    """The HTTP method for the API operation."""

    api_path: Optional[str] = Field(default=UNSET, alias="apiPath")
    """The path to the API operation."""

    confirmation_state: Optional[ConfirmationStateOrStr] = Field(default=UNSET, alias="confirmationState")
    """Controls the API operations or functions to invoke based on the user confirmation."""

    response_state: Optional[ResponseStateOrStr] = Field(default=UNSET, alias="responseState")
    """Controls the final response state returned to end user when API/Function execution failed. When this state is
    FAILURE, the request would fail with dependency failure exception. When this state is REPROMPT, the API/function
    response will be sent to model for re-prompt"""

    http_status_code: Optional[int] = Field(default=UNSET, alias="httpStatusCode")
    """http status code from API execution response (for example: 200, 400, 500)."""

    response_body: Optional[dict[str, ContentBody]] = Field(default=UNSET, alias="responseBody")
    """The response body from the API operation. The key of the object is the content type (currently, only TEXT is
    supported). The response may be returned directly or from the Lambda function."""

    agent_id: Optional[str] = Field(default=UNSET, alias="agentId")
    """The agent's ID."""


class ApiResultModelDict(TypedDict):
    action_group: str
    http_method: NotRequired[str]
    api_path: NotRequired[str]
    confirmation_state: NotRequired[ConfirmationStateOrStr]
    response_state: NotRequired[ResponseStateOrStr]
    http_status_code: NotRequired[int]
    response_body: NotRequired[dict[str, ContentBodyDict]]
    agent_id: NotRequired[str]
