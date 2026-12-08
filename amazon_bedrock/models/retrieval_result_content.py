from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audio_segment import AudioSegment, AudioSegmentDict
from .enums.type_retrieval_result_content import TypeRetrievalResultContentOrStr
from .retrieval_result_content_column import RetrievalResultContentColumn, RetrievalResultContentColumnDict
from .video_segment import VideoSegment, VideoSegmentDict


class RetrievalResultContent(SdkBaseModel):
    type_: Optional[TypeRetrievalResultContentOrStr] = Field(default=UNSET, alias="type")
    """The type of content in the retrieval result."""

    text: Optional[str] = UNSET
    """The cited text from the data source."""

    byte_content: Optional[str] = Field(default=UNSET, alias="byteContent")
    """A data URI with base64-encoded content from the data source. The URI is in the following format: returned in the
    following format: data:image/jpeg;base64,${base64-encoded string}."""

    video: Optional[VideoSegment] = UNSET
    audio: Optional[AudioSegment] = UNSET
    row: Optional[list[RetrievalResultContentColumn]] = UNSET
    """Specifies information about the rows with the cells to return in retrieval."""


class RetrievalResultContentDict(TypedDict):
    type_: NotRequired[TypeRetrievalResultContentOrStr]
    text: NotRequired[str]
    byte_content: NotRequired[str]
    video: NotRequired[VideoSegmentDict]
    audio: NotRequired[AudioSegmentDict]
    row: NotRequired[list[RetrievalResultContentColumnDict]]
