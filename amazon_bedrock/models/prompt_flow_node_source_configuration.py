from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prompt_flow_node_inline_configuration import (
    PromptFlowNodeInlineConfiguration,
    PromptFlowNodeInlineConfigurationDict,
)
from .prompt_flow_node_resource_configuration import (
    PromptFlowNodeResourceConfiguration,
    PromptFlowNodeResourceConfigurationDict,
)


class PromptFlowNodeSourceConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    resource: Optional[PromptFlowNodeResourceConfiguration] = UNSET
    inline: Optional[PromptFlowNodeInlineConfiguration] = UNSET


class PromptFlowNodeSourceConfigurationDict(TypedDict):
    resource: NotRequired[PromptFlowNodeResourceConfigurationDict]
    inline: NotRequired[PromptFlowNodeInlineConfigurationDict]
