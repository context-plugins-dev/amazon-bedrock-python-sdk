from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceRequestTagResource(SdkBaseModel):
    resource_arn: str = Field(alias="resourceARN")
    """The Amazon Resource Name (ARN) of the resource to tag."""

    tags: list[TagModel]
    """Tags to associate with the resource."""


class TagResourceRequestTagResourceDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
