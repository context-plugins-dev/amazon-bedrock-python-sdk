from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Validator(SdkBaseModel):
    s3_uri: str = Field(alias="s3Uri")
    """The S3 URI where the validation data is stored."""


class ValidatorDict(TypedDict):
    s3_uri: str
