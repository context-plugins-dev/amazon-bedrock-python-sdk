from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceARN")
    tag_keys: list[str] = Field(alias="tagKeys")


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
