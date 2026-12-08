from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_agent_core_runtime_environment import (
    HarnessAgentCoreRuntimeEnvironment,
    HarnessAgentCoreRuntimeEnvironmentDict,
)


class HarnessEnvironmentProvider(SdkBaseModel):
    """Exactly one member is set."""

    agent_core_runtime_environment: Optional[HarnessAgentCoreRuntimeEnvironment] = Field(
        default=UNSET, alias="agentCoreRuntimeEnvironment"
    )


class HarnessEnvironmentProviderDict(TypedDict):
    agent_core_runtime_environment: NotRequired[HarnessAgentCoreRuntimeEnvironmentDict]
