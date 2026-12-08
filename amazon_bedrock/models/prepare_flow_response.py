from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_prepare_flow_response import StatusPrepareFlowResponseOrStr


class PrepareFlowResponse(SdkBaseModel):
    id: str
    """The unique identifier of the flow."""

    status: StatusPrepareFlowResponseOrStr
    """The status of the flow. When you submit this request, the status will be NotPrepared. If preparation succeeds,
    the status becomes Prepared. If it fails, the status becomes FAILED."""


class PrepareFlowResponseDict(TypedDict):
    id: str
    status: StatusPrepareFlowResponseOrStr
