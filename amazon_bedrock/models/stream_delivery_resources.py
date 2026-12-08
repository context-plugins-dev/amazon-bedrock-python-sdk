from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .stream_delivery_resource import StreamDeliveryResource, StreamDeliveryResourceDict


class StreamDeliveryResources(SdkBaseModel):
    resources: list[StreamDeliveryResource]
    """List of stream delivery resource configurations."""


class StreamDeliveryResourcesDict(TypedDict):
    resources: list[StreamDeliveryResourceDict]
