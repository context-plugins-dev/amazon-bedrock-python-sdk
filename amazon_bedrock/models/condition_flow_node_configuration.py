from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .flow_condition import FlowCondition, FlowConditionDict


class ConditionFlowNodeConfiguration(SdkBaseModel):
    conditions: list[FlowCondition]
    """An array of conditions. Each member contains the name of a condition and an expression that defines the
    condition."""


class ConditionFlowNodeConfigurationDict(TypedDict):
    conditions: list[FlowConditionDict]
