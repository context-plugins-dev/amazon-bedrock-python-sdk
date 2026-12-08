from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .http_connector_target_configuration import HttpConnectorTargetConfiguration, HttpConnectorTargetConfigurationDict
from .passthrough_target_configuration import PassthroughTargetConfiguration, PassthroughTargetConfigurationDict
from .runtime_target_configuration import RuntimeTargetConfiguration, RuntimeTargetConfigurationDict


class HttpTargetConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    agentcore_runtime: Optional[RuntimeTargetConfiguration] = Field(default=UNSET, alias="agentcoreRuntime")
    passthrough: Optional[PassthroughTargetConfiguration] = UNSET
    connector: Optional[HttpConnectorTargetConfiguration] = UNSET


class HttpTargetConfigurationDict(TypedDict):
    agentcore_runtime: NotRequired[RuntimeTargetConfigurationDict]
    passthrough: NotRequired[PassthroughTargetConfigurationDict]
    connector: NotRequired[HttpConnectorTargetConfigurationDict]
