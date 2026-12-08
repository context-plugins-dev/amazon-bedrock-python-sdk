from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EventBridgeConfiguration(SdkBaseModel):
    event_bridge_enabled: bool = Field(alias="eventBridgeEnabled")
    """Event bridge flag."""


class EventBridgeConfigurationDict(TypedDict):
    event_bridge_enabled: bool
