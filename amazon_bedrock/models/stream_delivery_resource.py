from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kinesis_resource import KinesisResource, KinesisResourceDict


class StreamDeliveryResource(SdkBaseModel):
    """Exactly one member is set."""

    kinesis: Optional[KinesisResource] = UNSET


class StreamDeliveryResourceDict(TypedDict):
    kinesis: NotRequired[KinesisResourceDict]
