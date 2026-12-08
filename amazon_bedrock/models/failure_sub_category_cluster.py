from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .root_cause_cluster import RootCauseCluster, RootCauseClusterDict


class FailureSubCategoryCluster(SdkBaseModel):
    cluster_id: int = Field(alias="clusterId")
    """The unique identifier of the failure subcategory cluster."""

    name: str
    """The name of the failure subcategory."""

    description: str
    """A description of the failure subcategory pattern."""

    affected_session_count: int = Field(alias="affectedSessionCount")
    """The number of sessions affected by this failure subcategory."""

    root_causes: list[RootCauseCluster] = Field(alias="rootCauses")
    """The list of root cause clusters identified within this subcategory."""


class FailureSubCategoryClusterDict(TypedDict):
    cluster_id: int
    name: str
    description: str
    affected_session_count: int
    root_causes: list[RootCauseClusterDict]
