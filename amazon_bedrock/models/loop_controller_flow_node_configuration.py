from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_condition import FlowCondition, FlowConditionDict


class LoopControllerFlowNodeConfiguration(SdkBaseModel):
    continue_condition: FlowCondition = Field(alias="continueCondition")
    max_iterations: Optional[int] = Field(default=UNSET, alias="maxIterations")
    """Specifies the maximum number of times the DoWhile loop can iterate before the flow exits the loop."""


class LoopControllerFlowNodeConfigurationDict(TypedDict):
    continue_condition: FlowConditionDict
    max_iterations: NotRequired[int]
