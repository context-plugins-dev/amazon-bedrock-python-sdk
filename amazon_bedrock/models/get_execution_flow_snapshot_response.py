from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetExecutionFlowSnapshotResponse(SdkBaseModel):
    flow_identifier: str = Field(alias="flowIdentifier")
    """The unique identifier of the flow."""

    flow_alias_identifier: str = Field(alias="flowAliasIdentifier")
    """The unique identifier of the flow alias used for the flow execution."""

    flow_version: str = Field(alias="flowVersion")
    """The version of the flow used for the flow execution."""

    execution_role_arn: str = Field(alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the IAM service role that's used by the flow execution."""

    definition: str
    """The flow definition used for the flow execution, including the nodes, connections, and configuration at the time
    when the execution started. The definition returns as a string that follows the structure of a FlowDefinition
    object."""

    customer_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="customerEncryptionKeyArn")
    """The Amazon Resource Name (ARN) of the customer managed KMS key that's used to encrypt the flow snapshot."""


class GetExecutionFlowSnapshotResponseDict(TypedDict):
    flow_identifier: str
    flow_alias_identifier: str
    flow_version: str
    execution_role_arn: str
    definition: str
    customer_encryption_key_arn: NotRequired[str]
