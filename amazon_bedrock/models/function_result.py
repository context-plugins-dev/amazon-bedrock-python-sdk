from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .content_body import ContentBody, ContentBodyDict
from .enums.confirmation_state_function_result import ConfirmationStateFunctionResultOrStr
from .enums.response_state import ResponseStateOrStr


class FunctionResult(SdkBaseModel):
    action_group: str = Field(alias="actionGroup")
    """The action group that the function belongs to."""

    confirmation_state: Optional[ConfirmationStateFunctionResultOrStr] = Field(default=UNSET, alias="confirmationState")
    """Contains the user confirmation information about the function that was called."""

    function: Optional[str] = UNSET
    """The name of the function that was called."""

    response_body: Optional[dict[str, ContentBody]] = Field(default=UNSET, alias="responseBody")
    """The response from the function call using the parameters. The response might be returned directly or from the
    Lambda function. Specify TEXT or IMAGES. The key of the object is the content type. You can only specify one type.
    If you specify IMAGES, you can specify only one image. You can specify images only when the function in the
    returnControlInvocationResults is a computer use action. For more information, see Configure an Amazon Bedrock Agent
    to complete tasks with computer use tools."""

    response_state: Optional[ResponseStateOrStr] = Field(default=UNSET, alias="responseState")
    """Controls the final response state returned to end user when API/Function execution failed. When this state is
    FAILURE, the request would fail with dependency failure exception. When this state is REPROMPT, the API/function
    response will be sent to model for re-prompt"""

    agent_id: Optional[str] = Field(default=UNSET, alias="agentId")
    """The agent's ID."""


class FunctionResultDict(TypedDict):
    action_group: str
    confirmation_state: NotRequired[ConfirmationStateFunctionResultOrStr]
    function: NotRequired[str]
    response_body: NotRequired[dict[str, ContentBodyDict]]
    response_state: NotRequired[ResponseStateOrStr]
    agent_id: NotRequired[str]
