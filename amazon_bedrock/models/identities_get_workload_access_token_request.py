from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdentitiesGetWorkloadAccessTokenRequest(SdkBaseModel):
    workload_name: str = Field(alias="workloadName")
    """The unique identifier for the registered workload."""


class IdentitiesGetWorkloadAccessTokenRequestDict(TypedDict):
    workload_name: str
