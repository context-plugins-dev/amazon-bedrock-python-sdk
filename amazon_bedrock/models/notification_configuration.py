from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .event_bridge_configuration import EventBridgeConfiguration, EventBridgeConfigurationDict


class NotificationConfiguration(SdkBaseModel):
    event_bridge_configuration: EventBridgeConfiguration = Field(alias="eventBridgeConfiguration")


class NotificationConfigurationDict(TypedDict):
    event_bridge_configuration: EventBridgeConfigurationDict
