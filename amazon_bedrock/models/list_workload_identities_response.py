from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workload_identity_type import WorkloadIdentityType, WorkloadIdentityTypeDict


class ListWorkloadIdentitiesResponse(SdkBaseModel):
    workload_identities: list[WorkloadIdentityType] = Field(alias="workloadIdentities")
    """The list of workload identities."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token for the next page of results."""


class ListWorkloadIdentitiesResponseDict(TypedDict):
    workload_identities: list[WorkloadIdentityTypeDict]
    next_token: NotRequired[str]
