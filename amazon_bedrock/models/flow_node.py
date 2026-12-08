from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_bedrock_flows_api import TypeAmazonBedrockFlowsApiOrStr
from .flow_node_configuration import FlowNodeConfiguration, FlowNodeConfigurationDict
from .flow_node_input import FlowNodeInput, FlowNodeInputDict
from .flow_node_output import FlowNodeOutput, FlowNodeOutputDict


class FlowNode(SdkBaseModel):
    name: str
    """A name for the node."""

    type_: TypeAmazonBedrockFlowsApiOrStr = Field(alias="type")
    """The type of node. This value must match the name of the key that you provide in the configuration you provide in
    the FlowNodeConfiguration field."""

    configuration: Optional[FlowNodeConfiguration] = UNSET
    """Exactly one member is set."""

    inputs: Optional[list[FlowNodeInput]] = UNSET
    """An array of objects, each of which contains information about an input into the node."""

    outputs: Optional[list[FlowNodeOutput]] = UNSET
    """A list of objects, each of which contains information about an output from the node."""


class FlowNodeDict(TypedDict):
    name: str
    type_: TypeAmazonBedrockFlowsApiOrStr
    configuration: NotRequired[FlowNodeConfigurationDict]
    inputs: NotRequired[list[FlowNodeInputDict]]
    outputs: NotRequired[list[FlowNodeOutputDict]]
