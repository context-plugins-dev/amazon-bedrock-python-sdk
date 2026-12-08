from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .metadata_attribute_value import MetadataAttributeValue, MetadataAttributeValueDict


class MetadataAttribute(SdkBaseModel):
    key: str
    """The key of the metadata attribute."""

    value: MetadataAttributeValue


class MetadataAttributeDict(TypedDict):
    key: str
    value: MetadataAttributeValueDict
