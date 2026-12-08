from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bidirectional_output_payload_part import BidirectionalOutputPayloadPart, BidirectionalOutputPayloadPartDict
from .internal_server_exception import InternalServerException, InternalServerExceptionDict
from .model_stream_error_exception import ModelStreamErrorException, ModelStreamErrorExceptionDict
from .model_timeout_exception import ModelTimeoutException, ModelTimeoutExceptionDict
from .service_unavailable_exception import ServiceUnavailableException, ServiceUnavailableExceptionDict
from .throttling_exception import ThrottlingException, ThrottlingExceptionDict
from .validation_exception import ValidationException, ValidationExceptionDict


class InvokeModelWithBidirectionalStreamOutput(SdkBaseModel):
    """Exactly one member is set."""

    chunk: Optional[BidirectionalOutputPayloadPart] = UNSET
    internal_server_exception: Optional[InternalServerException] = Field(default=UNSET, alias="internalServerException")
    model_stream_error_exception: Optional[ModelStreamErrorException] = Field(
        default=UNSET, alias="modelStreamErrorException"
    )
    validation_exception: Optional[ValidationException] = Field(default=UNSET, alias="validationException")
    throttling_exception: Optional[ThrottlingException] = Field(default=UNSET, alias="throttlingException")
    model_timeout_exception: Optional[ModelTimeoutException] = Field(default=UNSET, alias="modelTimeoutException")
    service_unavailable_exception: Optional[ServiceUnavailableException] = Field(
        default=UNSET, alias="serviceUnavailableException"
    )


class InvokeModelWithBidirectionalStreamOutputDict(TypedDict):
    chunk: NotRequired[BidirectionalOutputPayloadPartDict]
    internal_server_exception: NotRequired[InternalServerExceptionDict]
    model_stream_error_exception: NotRequired[ModelStreamErrorExceptionDict]
    validation_exception: NotRequired[ValidationExceptionDict]
    throttling_exception: NotRequired[ThrottlingExceptionDict]
    model_timeout_exception: NotRequired[ModelTimeoutExceptionDict]
    service_unavailable_exception: NotRequired[ServiceUnavailableExceptionDict]
