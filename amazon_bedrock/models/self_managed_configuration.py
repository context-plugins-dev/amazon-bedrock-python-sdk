from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .invocation_configuration import InvocationConfiguration, InvocationConfigurationDict
from .trigger_condition import TriggerCondition, TriggerConditionDict


class SelfManagedConfiguration(SdkBaseModel):
    trigger_conditions: list[TriggerCondition] = Field(alias="triggerConditions")
    """A list of conditions that trigger memory processing."""

    invocation_configuration: InvocationConfiguration = Field(alias="invocationConfiguration")
    historical_context_window_size: int = Field(alias="historicalContextWindowSize")
    """The number of historical messages to include in processing context."""


class SelfManagedConfigurationDict(TypedDict):
    trigger_conditions: list[TriggerConditionDict]
    invocation_configuration: InvocationConfigurationDict
    historical_context_window_size: int
