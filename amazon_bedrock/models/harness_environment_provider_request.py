from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_agent_core_runtime_environment_request import (
    HarnessAgentCoreRuntimeEnvironmentRequest,
    HarnessAgentCoreRuntimeEnvironmentRequestDict,
)


class HarnessEnvironmentProviderRequest(SdkBaseModel):
    """Exactly one member is set."""

    agent_core_runtime_environment: Optional[HarnessAgentCoreRuntimeEnvironmentRequest] = Field(
        default=UNSET, alias="agentCoreRuntimeEnvironment"
    )


class HarnessEnvironmentProviderRequestDict(TypedDict):
    agent_core_runtime_environment: NotRequired[HarnessAgentCoreRuntimeEnvironmentRequestDict]
