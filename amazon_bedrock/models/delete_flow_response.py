from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteFlowResponse(SdkBaseModel):
    id: str
    """The unique identifier of the flow."""


class DeleteFlowResponseDict(TypedDict):
    id: str
