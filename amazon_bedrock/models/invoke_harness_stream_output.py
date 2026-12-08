from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_validation_exception import (
    BedrockAgentcoreValidationException,
    BedrockAgentcoreValidationExceptionDict,
)
from .harness_content_block_delta_event import HarnessContentBlockDeltaEvent, HarnessContentBlockDeltaEventDict
from .harness_content_block_start_event import HarnessContentBlockStartEvent, HarnessContentBlockStartEventDict
from .harness_content_block_stop_event import HarnessContentBlockStopEvent, HarnessContentBlockStopEventDict
from .harness_hook_event import HarnessHookEvent, HarnessHookEventDict
from .harness_message_start_event import HarnessMessageStartEvent, HarnessMessageStartEventDict
from .harness_message_stop_event import HarnessMessageStopEvent, HarnessMessageStopEventDict
from .harness_metadata_event import HarnessMetadataEvent, HarnessMetadataEventDict
from .internal_server_exception import InternalServerException, InternalServerExceptionDict
from .runtime_client_error import RuntimeClientError, RuntimeClientErrorDict


class InvokeHarnessStreamOutput(SdkBaseModel):
    """Exactly one member is set."""

    message_start: Optional[HarnessMessageStartEvent] = Field(default=UNSET, alias="messageStart")
    content_block_start: Optional[HarnessContentBlockStartEvent] = Field(default=UNSET, alias="contentBlockStart")
    content_block_delta: Optional[HarnessContentBlockDeltaEvent] = Field(default=UNSET, alias="contentBlockDelta")
    content_block_stop: Optional[HarnessContentBlockStopEvent] = Field(default=UNSET, alias="contentBlockStop")
    message_stop: Optional[HarnessMessageStopEvent] = Field(default=UNSET, alias="messageStop")
    metadata: Optional[HarnessMetadataEvent] = UNSET
    internal_server_exception: Optional[InternalServerException] = Field(default=UNSET, alias="internalServerException")
    validation_exception: Optional[BedrockAgentcoreValidationException] = Field(
        default=UNSET, alias="validationException"
    )
    runtime_client_error: Optional[RuntimeClientError] = Field(default=UNSET, alias="runtimeClientError")
    hook_event: Optional[HarnessHookEvent] = Field(default=UNSET, alias="hookEvent")


class InvokeHarnessStreamOutputDict(TypedDict):
    message_start: NotRequired[HarnessMessageStartEventDict]
    content_block_start: NotRequired[HarnessContentBlockStartEventDict]
    content_block_delta: NotRequired[HarnessContentBlockDeltaEventDict]
    content_block_stop: NotRequired[HarnessContentBlockStopEventDict]
    message_stop: NotRequired[HarnessMessageStopEventDict]
    metadata: NotRequired[HarnessMetadataEventDict]
    internal_server_exception: NotRequired[InternalServerExceptionDict]
    validation_exception: NotRequired[BedrockAgentcoreValidationExceptionDict]
    runtime_client_error: NotRequired[RuntimeClientErrorDict]
    hook_event: NotRequired[HarnessHookEventDict]
