from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .storage_flow_node_s3_configuration import StorageFlowNodeS3Configuration, StorageFlowNodeS3ConfigurationDict


class StorageFlowNodeServiceConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[StorageFlowNodeS3Configuration] = UNSET


class StorageFlowNodeServiceConfigurationDict(TypedDict):
    s3: NotRequired[StorageFlowNodeS3ConfigurationDict]
