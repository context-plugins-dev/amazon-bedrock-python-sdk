from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_conditional_connection_configuration import (
    FlowConditionalConnectionConfiguration,
    FlowConditionalConnectionConfigurationDict,
)
from .flow_data_connection_configuration import FlowDataConnectionConfiguration, FlowDataConnectionConfigurationDict


class FlowConnectionConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    data: Optional[FlowDataConnectionConfiguration] = UNSET
    conditional: Optional[FlowConditionalConnectionConfiguration] = UNSET


class FlowConnectionConfigurationDict(TypedDict):
    data: NotRequired[FlowDataConnectionConfigurationDict]
    conditional: NotRequired[FlowConditionalConnectionConfigurationDict]
