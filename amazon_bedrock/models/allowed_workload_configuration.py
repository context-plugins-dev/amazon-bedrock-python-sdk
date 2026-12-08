from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hosting_environment import HostingEnvironment, HostingEnvironmentDict


class AllowedWorkloadConfiguration(SdkBaseModel):
    hosting_environments: Optional[list[HostingEnvironment]] = Field(default=UNSET, alias="hostingEnvironments")
    """The list of hosting environments whose workloads are allowed to invoke the target. At launch, the only supported
    hosting environment is AgentCore Gateway."""

    workload_identities: Optional[list[str]] = Field(default=UNSET, alias="workloadIdentities")
    """The list of workload identities that are allowed to invoke the target."""


class AllowedWorkloadConfigurationDict(TypedDict):
    hosting_environments: NotRequired[list[HostingEnvironmentDict]]
    workload_identities: NotRequired[list[str]]
