from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreControlVpcConfig(SdkBaseModel):
    security_groups: list[str] = Field(alias="securityGroups")
    """The security groups associated with the VPC configuration."""

    subnets: list[str]
    """The subnets associated with the VPC configuration."""

    require_service_s3_endpoint: Optional[bool] = Field(default=UNSET, alias="requireServiceS3Endpoint")
    """This field applies only to Agent Runtimes. It is not applicable to Browsers or Code Interpreters. Controls
    whether a service-managed Amazon S3 gateway endpoint is provisioned in the VPC network topology for the agent
    runtime. This gateway is used by Amazon Bedrock AgentCore Runtime to download code and container images during agent
    startup. Starting May 5, 2026, Amazon Bedrock AgentCore Runtime is gradually rolling out a change to how network
    isolation is configured for VPC mode agents. Agent runtimes created on or after this rollout will no longer include
    the service-managed Amazon S3 gateway"""


class BedrockAgentcoreControlVpcConfigDict(TypedDict):
    security_groups: list[str]
    subnets: list[str]
    require_service_s3_endpoint: NotRequired[bool]
