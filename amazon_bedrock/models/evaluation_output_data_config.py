from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EvaluationOutputDataConfig(SdkBaseModel):
    s3_uri: str = Field(alias="s3Uri")
    """The Amazon S3 URI where the results of the evaluation job are saved."""


class EvaluationOutputDataConfigDict(TypedDict):
    s3_uri: str
