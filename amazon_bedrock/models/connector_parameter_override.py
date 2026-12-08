from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectorParameterOverride(SdkBaseModel):
    path: str
    """A JSON Pointer path identifying the parameter (for example, /numberOfResults or /filter)."""

    description: Optional[str] = UNSET
    """An agent-facing description override for this parameter."""

    visible: Optional[bool] = UNSET
    """Whether this parameter is visible to the agent. If not specified, uses the service default."""


class ConnectorParameterOverrideDict(TypedDict):
    path: str
    description: NotRequired[str]
    visible: NotRequired[bool]
