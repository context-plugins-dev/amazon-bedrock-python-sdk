from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_input import FlowInput, FlowInputDict
from .model_performance_configuration import ModelPerformanceConfiguration, ModelPerformanceConfigurationDict


class FlowsAliasesRequestInvokeFlow(SdkBaseModel):
    inputs: list[FlowInput]
    """A list of objects, each containing information about an input into the flow."""

    enable_trace: Optional[bool] = Field(default=UNSET, alias="enableTrace")
    """Specifies whether to return the trace for the flow or not. Traces track inputs and outputs for nodes in the flow.
    For more information, see Track each step in your prompt flow by viewing its trace in Amazon Bedrock."""

    model_performance_configuration: Optional[ModelPerformanceConfiguration] = Field(
        default=UNSET, alias="modelPerformanceConfiguration"
    )
    execution_id: Optional[str] = Field(default=UNSET, alias="executionId")
    """The unique identifier for the current flow execution. If you don't provide a value, Amazon Bedrock creates the
    identifier for you."""


class FlowsAliasesRequestInvokeFlowDict(TypedDict):
    inputs: list[FlowInputDict]
    enable_trace: NotRequired[bool]
    model_performance_configuration: NotRequired[ModelPerformanceConfigurationDict]
    execution_id: NotRequired[str]
