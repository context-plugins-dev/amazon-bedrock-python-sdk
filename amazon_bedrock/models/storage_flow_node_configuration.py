from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .storage_flow_node_service_configuration import (
    StorageFlowNodeServiceConfiguration,
    StorageFlowNodeServiceConfigurationDict,
)


class StorageFlowNodeConfiguration(SdkBaseModel):
    service_configuration: StorageFlowNodeServiceConfiguration = Field(alias="serviceConfiguration")
    """Exactly one member is set."""


class StorageFlowNodeConfigurationDict(TypedDict):
    service_configuration: StorageFlowNodeServiceConfigurationDict
