from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .http_connector_source import HttpConnectorSource, HttpConnectorSourceDict


class HttpConnectorTargetConfiguration(SdkBaseModel):
    source: HttpConnectorSource
    parameters: Optional[dict[str, str]] = UNSET
    """The resource parameters for this connector (for example, memoryId). The service validates these parameters
    against the request path at runtime."""


class HttpConnectorTargetConfigurationDict(TypedDict):
    source: HttpConnectorSourceDict
    parameters: NotRequired[dict[str, str]]
