from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_input import FlowInput, FlowInputDict
from .model_performance_configuration import ModelPerformanceConfiguration, ModelPerformanceConfigurationDict


class FlowsAliasesExecutionsRequest(SdkBaseModel):
    flow_execution_name: Optional[str] = Field(default=UNSET, alias="flowExecutionName")
    """The unique name for the flow execution. If you don't provide one, a system-generated name is used."""

    inputs: list[FlowInput]
    """The input data required for the flow execution. This must match the input schema defined in the flow."""

    model_performance_configuration: Optional[ModelPerformanceConfiguration] = Field(
        default=UNSET, alias="modelPerformanceConfiguration"
    )


class FlowsAliasesExecutionsRequestDict(TypedDict):
    flow_execution_name: NotRequired[str]
    inputs: list[FlowInputDict]
    model_performance_configuration: NotRequired[ModelPerformanceConfigurationDict]
