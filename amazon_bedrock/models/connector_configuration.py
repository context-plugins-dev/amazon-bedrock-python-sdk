from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_parameter_override import ConnectorParameterOverride, ConnectorParameterOverrideDict


class ConnectorConfiguration(SdkBaseModel):
    name: str
    """The tool or operation name (for example, retrieve or webSearch)."""

    description: Optional[str] = UNSET
    """An agent-facing description override for this tool."""

    parameter_values: Optional[dict[str, Any]] = Field(default=UNSET, alias="parameterValues")
    """Parameters to set as fixed or default values when provisioning this tool."""

    parameter_overrides: Optional[list[ConnectorParameterOverride]] = Field(default=UNSET, alias="parameterOverrides")
    """Parameters to expose to the agent at runtime, with optional description overrides."""


class ConnectorConfigurationDict(TypedDict):
    name: str
    description: NotRequired[str]
    parameter_values: NotRequired[dict[str, Any]]
    parameter_overrides: NotRequired[list[ConnectorParameterOverrideDict]]
