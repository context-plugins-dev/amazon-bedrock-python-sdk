from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_flow_connection import TypeFlowConnectionOrStr
from .flow_connection_configuration import FlowConnectionConfiguration, FlowConnectionConfigurationDict


class FlowConnection(SdkBaseModel):
    type_: TypeFlowConnectionOrStr = Field(alias="type")
    """Whether the source node that the connection begins from is a condition node (Conditional) or not (Data)."""

    name: str
    """A name for the connection that you can reference."""

    source: str
    """The node that the connection starts at."""

    target: str
    """The node that the connection ends at."""

    configuration: Optional[FlowConnectionConfiguration] = UNSET
    """Exactly one member is set."""


class FlowConnectionDict(TypedDict):
    type_: TypeFlowConnectionOrStr
    name: str
    source: str
    target: str
    configuration: NotRequired[FlowConnectionConfigurationDict]
