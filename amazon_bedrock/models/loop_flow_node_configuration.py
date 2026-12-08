from __future__ import annotations

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from ..core import SdkBaseModel

if TYPE_CHECKING:
    from .flow_definition import FlowDefinition, FlowDefinitionDict


class LoopFlowNodeConfiguration(SdkBaseModel):
    definition: FlowDefinition


class LoopFlowNodeConfigurationDict(TypedDict):
    definition: FlowDefinitionDict
