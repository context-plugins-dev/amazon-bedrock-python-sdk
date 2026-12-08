from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_flows_api import StatusAmazonBedrockFlowsApiOrStr
from .flow_definition import FlowDefinition, FlowDefinitionDict


class CreateFlowResponse(SdkBaseModel):
    name: str
    """The name of the flow."""

    description: Optional[str] = UNSET
    """The description of the flow."""

    execution_role_arn: str = Field(alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the service role with permissions to create a flow. For more information, see
    Create a service role for flows in Amazon Bedrock in the Amazon Bedrock User Guide."""

    customer_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="customerEncryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key that you encrypted the flow with."""

    id: str
    """The unique identifier of the flow."""

    arn: str
    """The Amazon Resource Name (ARN) of the flow."""

    status: StatusAmazonBedrockFlowsApiOrStr
    """The status of the flow. When you submit this request, the status will be NotPrepared. If creation fails, the
    status becomes Failed."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the flow was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the flow was last updated."""

    version: str
    """The version of the flow. When you create a flow, the version created is the DRAFT version."""

    definition: Optional[FlowDefinition] = UNSET


class CreateFlowResponseDict(TypedDict):
    name: str
    description: NotRequired[str]
    execution_role_arn: str
    customer_encryption_key_arn: NotRequired[str]
    id: str
    arn: str
    status: StatusAmazonBedrockFlowsApiOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    version: str
    definition: NotRequired[FlowDefinitionDict]
