from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .failure_category_cluster import FailureCategoryCluster, FailureCategoryClusterDict


class FailureAnalysisResultContent(SdkBaseModel):
    failures: list[FailureCategoryCluster]
    """The list of failure category clusters identified across analyzed sessions."""


class FailureAnalysisResultContentDict(TypedDict):
    failures: list[FailureCategoryClusterDict]
