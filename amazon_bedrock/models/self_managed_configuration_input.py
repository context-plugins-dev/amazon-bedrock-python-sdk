from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invocation_configuration_input import InvocationConfigurationInput, InvocationConfigurationInputDict
from .trigger_condition_input import TriggerConditionInput, TriggerConditionInputDict


class SelfManagedConfigurationInput(SdkBaseModel):
    trigger_conditions: Optional[list[TriggerConditionInput]] = Field(default=UNSET, alias="triggerConditions")
    """A list of conditions that trigger memory processing."""

    invocation_configuration: InvocationConfigurationInput = Field(alias="invocationConfiguration")
    historical_context_window_size: Optional[int] = Field(default=UNSET, alias="historicalContextWindowSize")
    """Number of historical messages to include in processing context."""


class SelfManagedConfigurationInputDict(TypedDict):
    trigger_conditions: NotRequired[list[TriggerConditionInputDict]]
    invocation_configuration: InvocationConfigurationInputDict
    historical_context_window_size: NotRequired[int]
