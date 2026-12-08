from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteEventOutput(SdkBaseModel):
    event_id: str = Field(alias="eventId")
    """The identifier of the event that was deleted."""


class DeleteEventOutputDict(TypedDict):
    event_id: str
