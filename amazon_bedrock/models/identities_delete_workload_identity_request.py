from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdentitiesDeleteWorkloadIdentityRequest(SdkBaseModel):
    name: str
    """The name of the workload identity to delete."""


class IdentitiesDeleteWorkloadIdentityRequestDict(TypedDict):
    name: str
