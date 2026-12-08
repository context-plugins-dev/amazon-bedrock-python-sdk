from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retrieval_flow_node_s3_configuration import RetrievalFlowNodeS3Configuration, RetrievalFlowNodeS3ConfigurationDict


class RetrievalFlowNodeServiceConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[RetrievalFlowNodeS3Configuration] = UNSET


class RetrievalFlowNodeServiceConfigurationDict(TypedDict):
    s3: NotRequired[RetrievalFlowNodeS3ConfigurationDict]
