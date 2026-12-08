from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetWorkloadAccessTokenResponse(SdkBaseModel):
    workload_access_token: str = Field(alias="workloadAccessToken")
    """An opaque token representing the identity of both the workload and the user."""


class GetWorkloadAccessTokenResponseDict(TypedDict):
    workload_access_token: str
