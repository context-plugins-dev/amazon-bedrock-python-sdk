from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetWorkloadAccessTokenForUserIdResponse(SdkBaseModel):
    workload_access_token: str = Field(alias="workloadAccessToken")
    """The access token for the specified workload."""


class GetWorkloadAccessTokenForUserIdResponseDict(TypedDict):
    workload_access_token: str
