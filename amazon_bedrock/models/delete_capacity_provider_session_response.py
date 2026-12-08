from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_delete_capacity_provider_session_response import StatusDeleteCapacityProviderSessionResponseOrStr


class DeleteCapacityProviderSessionResponse(SdkBaseModel):
    capacity_provider_arn: str = Field(alias="capacityProviderArn")
    """The Amazon Resource Name (ARN) of the capacity provider associated with the deleted session."""

    session_id: str = Field(alias="sessionId")
    """The unique identifier of the deleted capacity provider session."""

    status: StatusDeleteCapacityProviderSessionResponseOrStr
    """The current status of the capacity provider session. When the status is Deleting, the session is being deleted
    and is not available. When the status is Deleted, the session is no longer available."""


class DeleteCapacityProviderSessionResponseDict(TypedDict):
    capacity_provider_arn: str
    session_id: str
    status: StatusDeleteCapacityProviderSessionResponseOrStr
