from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .approval_configuration import ApprovalConfiguration, ApprovalConfigurationDict
from .authorizer_configuration import AuthorizerConfiguration, AuthorizerConfigurationDict
from .enums.authorizer_type_update_registry_response import AuthorizerTypeUpdateRegistryResponseOrStr
from .enums.status_update_registry_response import StatusUpdateRegistryResponseOrStr


class UpdateRegistryResponse(SdkBaseModel):
    name: str
    """The name of the updated registry."""

    description: Optional[str] = UNSET
    """The description of the updated registry."""

    registry_id: str = Field(alias="registryId")
    """The unique identifier of the updated registry."""

    registry_arn: str = Field(alias="registryArn")
    """The Amazon Resource Name (ARN) of the updated registry."""

    authorizer_type: Optional[AuthorizerTypeUpdateRegistryResponseOrStr] = Field(default=UNSET, alias="authorizerType")
    """The type of authorizer used by the updated registry. This controls the authorization method for the Search and
    Invoke APIs used by consumers. CUSTOM_JWT - Authorize with a bearer token. AWS_IAM - Authorize with your Amazon Web
    Services IAM credentials."""

    authorizer_configuration: Optional[AuthorizerConfiguration] = Field(default=UNSET, alias="authorizerConfiguration")
    """Exactly one member is set."""

    approval_configuration: Optional[ApprovalConfiguration] = Field(default=UNSET, alias="approvalConfiguration")
    status: StatusUpdateRegistryResponseOrStr
    """The current status of the updated registry. Possible values include CREATING, READY, UPDATING, CREATE_FAILED,
    UPDATE_FAILED, DELETING, and DELETE_FAILED."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the current status of the updated registry."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the registry was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the registry was last updated."""


class UpdateRegistryResponseDict(TypedDict):
    name: str
    description: NotRequired[str]
    registry_id: str
    registry_arn: str
    authorizer_type: NotRequired[AuthorizerTypeUpdateRegistryResponseOrStr]
    authorizer_configuration: NotRequired[AuthorizerConfigurationDict]
    approval_configuration: NotRequired[ApprovalConfigurationDict]
    status: StatusUpdateRegistryResponseOrStr
    status_reason: NotRequired[str]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
