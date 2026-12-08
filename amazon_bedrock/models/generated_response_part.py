from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .text_response_part import TextResponsePart, TextResponsePartDict


class GeneratedResponsePart(SdkBaseModel):
    text_response_part: Optional[TextResponsePart] = Field(default=UNSET, alias="textResponsePart")


class GeneratedResponsePartDict(TypedDict):
    text_response_part: NotRequired[TextResponsePartDict]
