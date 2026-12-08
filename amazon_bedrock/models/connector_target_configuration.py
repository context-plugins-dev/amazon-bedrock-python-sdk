from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_configuration import ConnectorConfiguration, ConnectorConfigurationDict
from .connector_source import ConnectorSource, ConnectorSourceDict


class ConnectorTargetConfiguration(SdkBaseModel):
    source: ConnectorSource
    enabled: Optional[list[str]] = UNSET
    """A list of tool names to enable from this connector. If absent, all tools provided by the connector are
    enabled."""

    configurations: Optional[list[ConnectorConfiguration]] = UNSET
    """A list of per-tool configurations for the connector."""


class ConnectorTargetConfigurationDict(TypedDict):
    source: ConnectorSourceDict
    enabled: NotRequired[list[str]]
    configurations: NotRequired[list[ConnectorConfigurationDict]]
