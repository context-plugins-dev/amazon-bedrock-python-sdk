from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inline_examples_source import InlineExamplesSource, InlineExamplesSourceDict
from .s3_source import S3Source, S3SourceDict


class DataSourceType(SdkBaseModel):
    """Exactly one member is set."""

    inline_examples: Optional[InlineExamplesSource] = Field(default=UNSET, alias="inlineExamples")
    s3_source: Optional[S3Source] = Field(default=UNSET, alias="s3Source")


class DataSourceTypeDict(TypedDict):
    inline_examples: NotRequired[InlineExamplesSourceDict]
    s3_source: NotRequired[S3SourceDict]
