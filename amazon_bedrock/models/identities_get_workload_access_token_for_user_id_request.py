from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdentitiesGetWorkloadAccessTokenForUserIdRequest(SdkBaseModel):
    workload_name: str = Field(alias="workloadName")
    """The name of the workload from which you want to retrieve the access token."""

    user_id: str = Field(alias="userId")
    """The ID of the user for whom you are retrieving the access token."""


class IdentitiesGetWorkloadAccessTokenForUserIdRequestDict(TypedDict):
    workload_name: str
    user_id: str
