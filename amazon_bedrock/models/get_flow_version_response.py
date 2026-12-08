from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_failed import StatusFailedOrStr
from .flow_definition import FlowDefinition, FlowDefinitionDict


class GetFlowVersionResponse(SdkBaseModel):
    name: str
    """The name of the version."""

    description: Optional[str] = UNSET
    """The description of the flow."""

    execution_role_arn: str = Field(alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the service role with permissions to create a flow. For more information, see
    Create a service role for flows in Amazon Bedrock in the Amazon Bedrock User Guide."""

    customer_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="customerEncryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key that the version of the flow is encrypted with."""

    id: str
    """The unique identifier of the flow."""

    arn: str
    """The Amazon Resource Name (ARN) of the flow."""

    status: StatusFailedOrStr
    """The status of the flow."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the flow was created."""

    version: str
    """The version of the flow for which information was retrieved."""

    definition: Optional[FlowDefinition] = UNSET


class GetFlowVersionResponseDict(TypedDict):
    name: str
    description: NotRequired[str]
    execution_role_arn: str
    customer_encryption_key_arn: NotRequired[str]
    id: str
    arn: str
    status: StatusFailedOrStr
    created_at: RFC3339DateTime
    version: str
    definition: NotRequired[FlowDefinitionDict]
