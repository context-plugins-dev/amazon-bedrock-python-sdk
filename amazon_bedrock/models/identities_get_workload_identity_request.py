from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdentitiesGetWorkloadIdentityRequest(SdkBaseModel):
    name: str
    """The name of the workload identity to retrieve."""


class IdentitiesGetWorkloadIdentityRequestDict(TypedDict):
    name: str
