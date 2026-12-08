from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .condition_result_event import ConditionResultEvent, ConditionResultEventDict
from .flow_execution_input_event import FlowExecutionInputEvent, FlowExecutionInputEventDict
from .flow_execution_output_event import FlowExecutionOutputEvent, FlowExecutionOutputEventDict
from .flow_failure_event import FlowFailureEvent, FlowFailureEventDict
from .node_action_event import NodeActionEvent, NodeActionEventDict
from .node_dependency_event import NodeDependencyEvent, NodeDependencyEventDict
from .node_failure_event import NodeFailureEvent, NodeFailureEventDict
from .node_input_event import NodeInputEvent, NodeInputEventDict
from .node_output_event import NodeOutputEvent, NodeOutputEventDict


class FlowExecutionEvent(SdkBaseModel):
    """Exactly one member is set."""

    flow_input_event: Optional[FlowExecutionInputEvent] = Field(default=UNSET, alias="flowInputEvent")
    flow_output_event: Optional[FlowExecutionOutputEvent] = Field(default=UNSET, alias="flowOutputEvent")
    node_input_event: Optional[NodeInputEvent] = Field(default=UNSET, alias="nodeInputEvent")
    node_output_event: Optional[NodeOutputEvent] = Field(default=UNSET, alias="nodeOutputEvent")
    condition_result_event: Optional[ConditionResultEvent] = Field(default=UNSET, alias="conditionResultEvent")
    node_failure_event: Optional[NodeFailureEvent] = Field(default=UNSET, alias="nodeFailureEvent")
    flow_failure_event: Optional[FlowFailureEvent] = Field(default=UNSET, alias="flowFailureEvent")
    node_action_event: Optional[NodeActionEvent] = Field(default=UNSET, alias="nodeActionEvent")
    node_dependency_event: Optional[NodeDependencyEvent] = Field(default=UNSET, alias="nodeDependencyEvent")


class FlowExecutionEventDict(TypedDict):
    flow_input_event: NotRequired[FlowExecutionInputEventDict]
    flow_output_event: NotRequired[FlowExecutionOutputEventDict]
    node_input_event: NotRequired[NodeInputEventDict]
    node_output_event: NotRequired[NodeOutputEventDict]
    condition_result_event: NotRequired[ConditionResultEventDict]
    node_failure_event: NotRequired[NodeFailureEventDict]
    flow_failure_event: NotRequired[FlowFailureEventDict]
    node_action_event: NotRequired[NodeActionEventDict]
    node_dependency_event: NotRequired[NodeDependencyEventDict]
