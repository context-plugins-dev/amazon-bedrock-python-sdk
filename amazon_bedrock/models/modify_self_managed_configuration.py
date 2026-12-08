from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .modify_invocation_configuration_input import (
    ModifyInvocationConfigurationInput,
    ModifyInvocationConfigurationInputDict,
)
from .trigger_condition_input import TriggerConditionInput, TriggerConditionInputDict


class ModifySelfManagedConfiguration(SdkBaseModel):
    trigger_conditions: Optional[list[TriggerConditionInput]] = Field(default=UNSET, alias="triggerConditions")
    """The updated list of conditions that trigger memory processing."""

    invocation_configuration: Optional[ModifyInvocationConfigurationInput] = Field(
        default=UNSET, alias="invocationConfiguration"
    )
    historical_context_window_size: Optional[int] = Field(default=UNSET, alias="historicalContextWindowSize")
    """The updated number of historical messages to include in processing context."""


class ModifySelfManagedConfigurationDict(TypedDict):
    trigger_conditions: NotRequired[list[TriggerConditionInputDict]]
    invocation_configuration: NotRequired[ModifyInvocationConfigurationInputDict]
    historical_context_window_size: NotRequired[int]
