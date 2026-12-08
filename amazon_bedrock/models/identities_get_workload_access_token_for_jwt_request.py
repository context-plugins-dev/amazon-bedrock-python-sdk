from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdentitiesGetWorkloadAccessTokenForJwtRequest(SdkBaseModel):
    workload_name: str = Field(alias="workloadName")
    """The unique identifier for the registered workload."""

    user_token: str = Field(alias="userToken")
    """The OAuth 2.0 token issued by the user's identity provider."""


class IdentitiesGetWorkloadAccessTokenForJwtRequestDict(TypedDict):
    workload_name: str
    user_token: str
