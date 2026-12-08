from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequestUntagResource(SdkBaseModel):
    resource_arn: str = Field(alias="resourceARN")
    """The Amazon Resource Name (ARN) of the resource to untag."""

    tag_keys: list[str] = Field(alias="tagKeys")
    """Tag keys of the tags to remove from the resource."""


class UntagResourceRequestUntagResourceDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
