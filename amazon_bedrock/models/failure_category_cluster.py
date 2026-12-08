from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .failure_sub_category_cluster import FailureSubCategoryCluster, FailureSubCategoryClusterDict


class FailureCategoryCluster(SdkBaseModel):
    cluster_id: int = Field(alias="clusterId")
    """The unique identifier of the failure category cluster."""

    name: str
    """The name of the failure category."""

    description: str
    """A description of the failure category pattern."""

    affected_session_count: int = Field(alias="affectedSessionCount")
    """The number of sessions affected by this failure category."""

    sub_categories: list[FailureSubCategoryCluster] = Field(alias="subCategories")
    """The list of failure subcategories within this category."""


class FailureCategoryClusterDict(TypedDict):
    cluster_id: int
    name: str
    description: str
    affected_session_count: int
    sub_categories: list[FailureSubCategoryClusterDict]
