from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .retrieval_flow_node_service_configuration import (
    RetrievalFlowNodeServiceConfiguration,
    RetrievalFlowNodeServiceConfigurationDict,
)


class RetrievalFlowNodeConfiguration(SdkBaseModel):
    service_configuration: RetrievalFlowNodeServiceConfiguration = Field(alias="serviceConfiguration")
    """Exactly one member is set."""


class RetrievalFlowNodeConfigurationDict(TypedDict):
    service_configuration: RetrievalFlowNodeServiceConfigurationDict
