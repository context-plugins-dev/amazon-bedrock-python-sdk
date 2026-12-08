from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HttpConnectorSource(SdkBaseModel):
    connector_id: str = Field(alias="connectorId")
    """The identifier for the HTTP connector integration."""


class HttpConnectorSourceDict(TypedDict):
    connector_id: str
