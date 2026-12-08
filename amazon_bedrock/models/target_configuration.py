from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .http_target_configuration import HttpTargetConfiguration, HttpTargetConfigurationDict
from .inference_target_configuration import InferenceTargetConfiguration, InferenceTargetConfigurationDict
from .mcp_target_configuration import McpTargetConfiguration, McpTargetConfigurationDict


class TargetConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    mcp: Optional[McpTargetConfiguration] = UNSET
    """Exactly one member is set."""

    http: Optional[HttpTargetConfiguration] = UNSET
    """Exactly one member is set."""

    inference: Optional[InferenceTargetConfiguration] = UNSET
    """Exactly one member is set."""


class TargetConfigurationDict(TypedDict):
    mcp: NotRequired[McpTargetConfigurationDict]
    http: NotRequired[HttpTargetConfigurationDict]
    inference: NotRequired[InferenceTargetConfigurationDict]
