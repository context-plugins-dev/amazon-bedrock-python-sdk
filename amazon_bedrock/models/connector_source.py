from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectorSource(SdkBaseModel):
    connector_id: str = Field(alias="connectorId")
    """The identifier for the connector integration (for example, bedrock-knowledge-bases)."""

    version: Optional[str] = UNSET
    """The version of the connector to use (for example, 1.1.0). If you don't specify a version, the service uses the
    latest available version."""


class ConnectorSourceDict(TypedDict):
    connector_id: str
    version: NotRequired[str]
