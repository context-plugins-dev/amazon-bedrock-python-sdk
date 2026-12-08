from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conversation_history import ConversationHistory, ConversationHistoryDict
from .input_file import InputFile, InputFileDict
from .invocation_result_member import InvocationResultMember, InvocationResultMemberDict


class InlineSessionState(SdkBaseModel):
    session_attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="sessionAttributes")
    """Contains attributes that persist across a session and the values of those attributes."""

    prompt_session_attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="promptSessionAttributes")
    """Contains attributes that persist across a session and the values of those attributes."""

    return_control_invocation_results: Optional[list[InvocationResultMember]] = Field(
        default=UNSET, alias="returnControlInvocationResults"
    )
    """Contains information about the results from the action group invocation. For more information, see Return control
    to the agent developer. If you include this field in the sessionState field, the inputText field will be ignored."""

    invocation_id: Optional[str] = Field(default=UNSET, alias="invocationId")
    """The identifier of the invocation of an action. This value must match the invocationId returned in the
    InvokeInlineAgent response for the action whose results are provided in the returnControlInvocationResults field.
    For more information, see Return control to the agent developer."""

    files: Optional[list[InputFile]] = UNSET
    """Contains information about the files used by code interpreter."""

    conversation_history: Optional[ConversationHistory] = Field(default=UNSET, alias="conversationHistory")


class InlineSessionStateDict(TypedDict):
    session_attributes: NotRequired[dict[str, str]]
    prompt_session_attributes: NotRequired[dict[str, str]]
    return_control_invocation_results: NotRequired[list[InvocationResultMemberDict]]
    invocation_id: NotRequired[str]
    files: NotRequired[list[InputFileDict]]
    conversation_history: NotRequired[ConversationHistoryDict]
