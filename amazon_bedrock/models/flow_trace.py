from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_trace_condition_node_result_event import (
    FlowTraceConditionNodeResultEvent,
    FlowTraceConditionNodeResultEventDict,
)
from .flow_trace_dependency_event import FlowTraceDependencyEvent, FlowTraceDependencyEventDict
from .flow_trace_node_action_event import FlowTraceNodeActionEvent, FlowTraceNodeActionEventDict
from .flow_trace_node_input_event import FlowTraceNodeInputEvent, FlowTraceNodeInputEventDict
from .flow_trace_node_output_event import FlowTraceNodeOutputEvent, FlowTraceNodeOutputEventDict


class FlowTrace(SdkBaseModel):
    """Exactly one member is set."""

    node_input_trace: Optional[FlowTraceNodeInputEvent] = Field(default=UNSET, alias="nodeInputTrace")
    node_output_trace: Optional[FlowTraceNodeOutputEvent] = Field(default=UNSET, alias="nodeOutputTrace")
    condition_node_result_trace: Optional[FlowTraceConditionNodeResultEvent] = Field(
        default=UNSET, alias="conditionNodeResultTrace"
    )
    node_action_trace: Optional[FlowTraceNodeActionEvent] = Field(default=UNSET, alias="nodeActionTrace")
    node_dependency_trace: Optional[FlowTraceDependencyEvent] = Field(default=UNSET, alias="nodeDependencyTrace")


class FlowTraceDict(TypedDict):
    node_input_trace: NotRequired[FlowTraceNodeInputEventDict]
    node_output_trace: NotRequired[FlowTraceNodeOutputEventDict]
    condition_node_result_trace: NotRequired[FlowTraceConditionNodeResultEventDict]
    node_action_trace: NotRequired[FlowTraceNodeActionEventDict]
    node_dependency_trace: NotRequired[FlowTraceDependencyEventDict]
