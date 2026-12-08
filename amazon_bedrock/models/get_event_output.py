from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .event import Event, EventDict


class GetEventOutput(SdkBaseModel):
    event: Event


class GetEventOutputDict(TypedDict):
    event: EventDict
