from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_definition import FlowDefinition, FlowDefinitionDict


class FlowsRequestCreateFlow(SdkBaseModel):
    name: str
    """A name for the flow."""

    description: Optional[str] = UNSET
    """A description for the flow."""

    execution_role_arn: str = Field(alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the service role with permissions to create and manage a flow. For more
    information, see Create a service role for flows in Amazon Bedrock in the Amazon Bedrock User Guide."""

    customer_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="customerEncryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key to encrypt the flow."""

    definition: Optional[FlowDefinition] = UNSET
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    tags: Optional[dict[str, str]] = UNSET
    """Any tags that you want to attach to the flow. For more information, see Tagging resources in Amazon Bedrock."""


class FlowsRequestCreateFlowDict(TypedDict):
    name: str
    description: NotRequired[str]
    execution_role_arn: str
    customer_encryption_key_arn: NotRequired[str]
    definition: NotRequired[FlowDefinitionDict]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
