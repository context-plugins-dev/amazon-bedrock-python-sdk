from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_variant_gnprsa import StatusVariantGnprsaOrStr
from .flow_definition import FlowDefinition, FlowDefinitionDict
from .flow_validation import FlowValidation, FlowValidationDict


class GetFlowResponse(SdkBaseModel):
    name: str
    """The name of the flow."""

    description: Optional[str] = UNSET
    """The description of the flow."""

    execution_role_arn: str = Field(alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the service role with permissions to create a flow. For more information, see
    Create a service row for flows in the Amazon Bedrock User Guide."""

    customer_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="customerEncryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key that the flow is encrypted with."""

    id: str
    """The unique identifier of the flow."""

    arn: str
    """The Amazon Resource Name (ARN) of the flow."""

    status: StatusVariantGnprsaOrStr
    """The status of the flow. The following statuses are possible: NotPrepared – The flow has been created or updated,
    but hasn't been prepared. If you just created the flow, you can't test it. If you updated the flow, the DRAFT
    version won't contain the latest changes for testing. Send a PrepareFlow request to package the latest changes into
    the DRAFT version. Preparing – The flow is being prepared so that the DRAFT version contains the latest changes for
    testing. Prepared – The flow is prepared and the DRAFT version contains the latest changes for testing. Failed – The
    last API operation that you"""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the flow was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the flow was last updated."""

    version: str
    """The version of the flow for which information was retrieved."""

    definition: Optional[FlowDefinition] = UNSET
    validations: Optional[list[FlowValidation]] = UNSET
    """A list of validation error messages related to the last failed operation on the flow."""


class GetFlowResponseDict(TypedDict):
    name: str
    description: NotRequired[str]
    execution_role_arn: str
    customer_encryption_key_arn: NotRequired[str]
    id: str
    arn: str
    status: StatusVariantGnprsaOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    version: str
    definition: NotRequired[FlowDefinitionDict]
    validations: NotRequired[list[FlowValidationDict]]
