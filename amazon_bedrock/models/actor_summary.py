from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActorSummary(SdkBaseModel):
    actor_id: str = Field(alias="actorId")
    """The unique identifier of the actor."""


class ActorSummaryDict(TypedDict):
    actor_id: str
