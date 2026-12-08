from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PermissionsConfiguration(SdkBaseModel):
    capacity_provider_operator_role_arn: str = Field(alias="capacityProviderOperatorRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that AgentCore assumes to manage the capacity provider, including
    launching, tagging, and terminating instances and their network interfaces. We recommend scoping this role to the
    minimum permissions that your workloads require."""


class PermissionsConfigurationDict(TypedDict):
    capacity_provider_operator_role_arn: str
