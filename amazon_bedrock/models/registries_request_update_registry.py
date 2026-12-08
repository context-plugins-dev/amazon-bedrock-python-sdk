from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .updated_approval_configuration import UpdatedApprovalConfiguration, UpdatedApprovalConfigurationDict
from .updated_authorizer_configuration import UpdatedAuthorizerConfiguration, UpdatedAuthorizerConfigurationDict
from .updated_description import UpdatedDescription, UpdatedDescriptionDict


class RegistriesRequestUpdateRegistry(SdkBaseModel):
    name: Optional[str] = UNSET
    """The updated name of the registry."""

    description: Optional[UpdatedDescription] = UNSET
    authorizer_configuration: Optional[UpdatedAuthorizerConfiguration] = Field(
        default=UNSET, alias="authorizerConfiguration"
    )
    approval_configuration: Optional[UpdatedApprovalConfiguration] = Field(default=UNSET, alias="approvalConfiguration")


class RegistriesRequestUpdateRegistryDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[UpdatedDescriptionDict]
    authorizer_configuration: NotRequired[UpdatedAuthorizerConfigurationDict]
    approval_configuration: NotRequired[UpdatedApprovalConfigurationDict]
