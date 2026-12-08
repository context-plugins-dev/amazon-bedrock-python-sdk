from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inline_payload import InlinePayload, InlinePayloadDict
from .s3_object import S3Object, S3ObjectDict


class InputConfiguration(SdkBaseModel):
    s3_object: Optional[S3Object] = Field(default=UNSET, alias="s3Object")
    inline_payload: Optional[InlinePayload] = Field(default=UNSET, alias="inlinePayload")
    """Exactly one member is set."""


class InputConfigurationDict(TypedDict):
    s3_object: NotRequired[S3ObjectDict]
    inline_payload: NotRequired[InlinePayloadDict]
