from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_model_configurations import BedrockModelConfigurations, BedrockModelConfigurationsDict
from .prompt_creation_configurations import PromptCreationConfigurations, PromptCreationConfigurationsDict
from .session_state import SessionState, SessionStateDict
from .streaming_configurations import StreamingConfigurations, StreamingConfigurationsDict


class AgentsAgentAliasesSessionsSessionIdTextRequest(SdkBaseModel):
    session_state: Optional[SessionState] = Field(default=UNSET, alias="sessionState")
    end_session: Optional[bool] = Field(default=UNSET, alias="endSession")
    """Specifies whether to end the session with the agent or not."""

    enable_trace: Optional[bool] = Field(default=UNSET, alias="enableTrace")
    """Specifies whether to turn on the trace or not to track the agent's reasoning process. For more information, see
    Trace enablement."""

    input_text: Optional[str] = Field(default=UNSET, alias="inputText")
    """The prompt text to send the agent. If you include returnControlInvocationResults in the sessionState field, the
    inputText field will be ignored."""

    memory_id: Optional[str] = Field(default=UNSET, alias="memoryId")
    """The unique identifier of the agent memory."""

    bedrock_model_configurations: Optional[BedrockModelConfigurations] = Field(
        default=UNSET, alias="bedrockModelConfigurations"
    )
    streaming_configurations: Optional[StreamingConfigurations] = Field(default=UNSET, alias="streamingConfigurations")
    prompt_creation_configurations: Optional[PromptCreationConfigurations] = Field(
        default=UNSET, alias="promptCreationConfigurations"
    )


class AgentsAgentAliasesSessionsSessionIdTextRequestDict(TypedDict):
    session_state: NotRequired[SessionStateDict]
    end_session: NotRequired[bool]
    enable_trace: NotRequired[bool]
    input_text: NotRequired[str]
    memory_id: NotRequired[str]
    bedrock_model_configurations: NotRequired[BedrockModelConfigurationsDict]
    streaming_configurations: NotRequired[StreamingConfigurationsDict]
    prompt_creation_configurations: NotRequired[PromptCreationConfigurationsDict]
