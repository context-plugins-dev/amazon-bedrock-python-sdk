from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_agent_core_memory_configuration import (
    HarnessAgentCoreMemoryConfiguration,
    HarnessAgentCoreMemoryConfigurationDict,
)
from .harness_managed_memory_configuration import (
    HarnessManagedMemoryConfiguration,
    HarnessManagedMemoryConfigurationDict,
)


class HarnessMemoryConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    agent_core_memory_configuration: Optional[HarnessAgentCoreMemoryConfiguration] = Field(
        default=UNSET, alias="agentCoreMemoryConfiguration"
    )
    managed_memory_configuration: Optional[HarnessManagedMemoryConfiguration] = Field(
        default=UNSET, alias="managedMemoryConfiguration"
    )
    disabled: Optional[dict[str, Any]] = UNSET


class HarnessMemoryConfigurationDict(TypedDict):
    agent_core_memory_configuration: NotRequired[HarnessAgentCoreMemoryConfigurationDict]
    managed_memory_configuration: NotRequired[HarnessManagedMemoryConfigurationDict]
    disabled: NotRequired[dict[str, Any]]
