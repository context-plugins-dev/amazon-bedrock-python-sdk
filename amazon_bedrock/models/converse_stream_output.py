from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .content_block_delta_event import ContentBlockDeltaEvent, ContentBlockDeltaEventDict
from .content_block_start_event import ContentBlockStartEvent, ContentBlockStartEventDict
from .content_block_stop_event import ContentBlockStopEvent, ContentBlockStopEventDict
from .converse_stream_metadata_event import ConverseStreamMetadataEvent, ConverseStreamMetadataEventDict
from .internal_server_exception import InternalServerException, InternalServerExceptionDict
from .message_start_event import MessageStartEvent, MessageStartEventDict
from .message_stop_event import MessageStopEvent, MessageStopEventDict
from .model_stream_error_exception import ModelStreamErrorException, ModelStreamErrorExceptionDict
from .service_unavailable_exception import ServiceUnavailableException, ServiceUnavailableExceptionDict
from .throttling_exception import ThrottlingException, ThrottlingExceptionDict
from .validation_exception import ValidationException, ValidationExceptionDict


class ConverseStreamOutput(SdkBaseModel):
    """Exactly one member is set."""

    message_start: Optional[MessageStartEvent] = Field(default=UNSET, alias="messageStart")
    content_block_start: Optional[ContentBlockStartEvent] = Field(default=UNSET, alias="contentBlockStart")
    content_block_delta: Optional[ContentBlockDeltaEvent] = Field(default=UNSET, alias="contentBlockDelta")
    content_block_stop: Optional[ContentBlockStopEvent] = Field(default=UNSET, alias="contentBlockStop")
    message_stop: Optional[MessageStopEvent] = Field(default=UNSET, alias="messageStop")
    metadata: Optional[ConverseStreamMetadataEvent] = UNSET
    internal_server_exception: Optional[InternalServerException] = Field(default=UNSET, alias="internalServerException")
    model_stream_error_exception: Optional[ModelStreamErrorException] = Field(
        default=UNSET, alias="modelStreamErrorException"
    )
    validation_exception: Optional[ValidationException] = Field(default=UNSET, alias="validationException")
    throttling_exception: Optional[ThrottlingException] = Field(default=UNSET, alias="throttlingException")
    service_unavailable_exception: Optional[ServiceUnavailableException] = Field(
        default=UNSET, alias="serviceUnavailableException"
    )


class ConverseStreamOutputDict(TypedDict):
    message_start: NotRequired[MessageStartEventDict]
    content_block_start: NotRequired[ContentBlockStartEventDict]
    content_block_delta: NotRequired[ContentBlockDeltaEventDict]
    content_block_stop: NotRequired[ContentBlockStopEventDict]
    message_stop: NotRequired[MessageStopEventDict]
    metadata: NotRequired[ConverseStreamMetadataEventDict]
    internal_server_exception: NotRequired[InternalServerExceptionDict]
    model_stream_error_exception: NotRequired[ModelStreamErrorExceptionDict]
    validation_exception: NotRequired[ValidationExceptionDict]
    throttling_exception: NotRequired[ThrottlingExceptionDict]
    service_unavailable_exception: NotRequired[ServiceUnavailableExceptionDict]
