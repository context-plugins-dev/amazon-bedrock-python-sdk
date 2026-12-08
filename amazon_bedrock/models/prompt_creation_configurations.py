from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PromptCreationConfigurations(SdkBaseModel):
    previous_conversation_turns_to_include: Optional[int] = Field(
        default=UNSET, alias="previousConversationTurnsToInclude"
    )
    """The number of previous conversations from the ongoing agent session to include in the conversation history of the
    agent prompt, during the current invocation. This gives you more granular control over the context that the model is
    made aware of, and helps the model remove older context which is no longer useful during the ongoing agent
    session."""

    exclude_previous_thinking_steps: Optional[bool] = Field(default=UNSET, alias="excludePreviousThinkingSteps")
    """If true, the service removes any content between &lt;thinking&gt; tags from previous conversations in an agent
    session. The service will only remove content from already processed turns. This helps you remove content which
    might not be useful for current and subsequent invocations. This can reduce the input token count and potentially
    save costs. The default value is false."""


class PromptCreationConfigurationsDict(TypedDict):
    previous_conversation_turns_to_include: NotRequired[int]
    exclude_previous_thinking_steps: NotRequired[bool]
