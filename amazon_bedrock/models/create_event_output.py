from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .event import Event, EventDict


class CreateEventOutput(SdkBaseModel):
    event: Event


class CreateEventOutputDict(TypedDict):
    event: EventDict
