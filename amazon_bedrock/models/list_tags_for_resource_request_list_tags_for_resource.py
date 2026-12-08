from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsForResourceRequestListTagsForResource(SdkBaseModel):
    resource_arn: str = Field(alias="resourceARN")
    """The Amazon Resource Name (ARN) of the resource."""


class ListTagsForResourceRequestListTagsForResourceDict(TypedDict):
    resource_arn: str
