from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metadata import Metadata, MetadataDict


class ActionGroupInvocationOutput(SdkBaseModel):
    text: Optional[str] = UNSET
    """The JSON-formatted string returned by the API invoked by the action group."""

    metadata: Optional[Metadata] = UNSET


class ActionGroupInvocationOutputDict(TypedDict):
    text: NotRequired[str]
    metadata: NotRequired[MetadataDict]
