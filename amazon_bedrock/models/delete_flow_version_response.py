from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteFlowVersionResponse(SdkBaseModel):
    id: str
    """The unique identifier of the flow."""

    version: str
    """The version of the flow being deleted."""


class DeleteFlowVersionResponseDict(TypedDict):
    id: str
    version: str
