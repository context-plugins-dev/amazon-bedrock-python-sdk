from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .approval_configuration import ApprovalConfiguration, ApprovalConfigurationDict
from .authorizer_configuration import AuthorizerConfiguration, AuthorizerConfigurationDict
from .enums.authorizer_type_registries_request import AuthorizerTypeRegistriesRequestOrStr


class RegistriesRequest(SdkBaseModel):
    name: str
    """The name of the registry. The name must be unique within your account and can contain alphanumeric characters and
    underscores."""

    description: Optional[str] = UNSET
    """A description of the registry."""

    authorizer_type: Optional[AuthorizerTypeRegistriesRequestOrStr] = Field(default=UNSET, alias="authorizerType")
    """The type of authorizer to use for the registry. This controls the authorization method for the Search and Invoke
    APIs used by consumers, and does not affect the standard CRUDL APIs for registry and registry record management used
    by administrators. CUSTOM_JWT - Authorize with a bearer token. AWS_IAM - Authorize with your Amazon Web Services IAM
    credentials."""

    authorizer_configuration: Optional[AuthorizerConfiguration] = Field(default=UNSET, alias="authorizerConfiguration")
    """Exactly one member is set."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    approval_configuration: Optional[ApprovalConfiguration] = Field(default=UNSET, alias="approvalConfiguration")


class RegistriesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    authorizer_type: NotRequired[AuthorizerTypeRegistriesRequestOrStr]
    authorizer_configuration: NotRequired[AuthorizerConfigurationDict]
    client_token: NotRequired[str]
    approval_configuration: NotRequired[ApprovalConfigurationDict]
