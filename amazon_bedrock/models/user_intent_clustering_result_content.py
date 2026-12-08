from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .user_intent_cluster import UserIntentCluster, UserIntentClusterDict


class UserIntentClusteringResultContent(SdkBaseModel):
    user_intents: list[UserIntentCluster] = Field(alias="userIntents")
    """The list of user intent clusters identified across analyzed sessions."""


class UserIntentClusteringResultContentDict(TypedDict):
    user_intents: list[UserIntentClusterDict]
