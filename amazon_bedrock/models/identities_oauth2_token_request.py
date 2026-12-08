from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.oauth2_flow import Oauth2FlowOrStr


class IdentitiesOauth2TokenRequest(SdkBaseModel):
    workload_identity_token: str = Field(alias="workloadIdentityToken")
    """The identity token of the workload from which you want to retrieve the OAuth2 token."""

    resource_credential_provider_name: str = Field(alias="resourceCredentialProviderName")
    """The name of the resource's credential provider."""

    scopes: list[str]
    """The OAuth scopes being requested."""

    oauth2_flow: Oauth2FlowOrStr = Field(alias="oauth2Flow")
    """The type of flow to be performed."""

    session_uri: Optional[str] = Field(default=UNSET, alias="sessionUri")
    """Unique identifier for the user's authentication session for retrieving OAuth2 tokens. This ID tracks the
    authorization flow state across multiple requests and responses during the OAuth2 authentication process."""

    resource_oauth2_return_url: Optional[str] = Field(default=UNSET, alias="resourceOauth2ReturnUrl")
    """The callback URL to redirect to after the OAuth 2.0 token retrieval is complete. This URL must be one of the
    provided URLs configured for the workload identity."""

    force_authentication: Optional[bool] = Field(default=UNSET, alias="forceAuthentication")
    """Indicates whether to always initiate a new three-legged OAuth (3LO) flow, regardless of any existing session."""

    custom_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="customParameters")
    """A map of custom parameters to include in the authorization request to the resource credential provider. These
    parameters are in addition to the standard OAuth 2.0 flow parameters, and will not override them."""

    custom_state: Optional[str] = Field(default=UNSET, alias="customState")
    """An opaque string that will be sent back to the callback URL provided in resourceOauth2ReturnUrl. This state
    should be used to protect the callback URL of your application against CSRF attacks by ensuring the response
    corresponds to the original request."""

    resources: Optional[list[str]] = UNSET
    """The resources to include in the token request. These are used to specify the target resources for which the
    OAuth2 token is being requested."""

    audiences: Optional[list[str]] = UNSET
    """The audiences to include in the token request. These are used to specify the intended recipients of the OAuth2
    token."""


class IdentitiesOauth2TokenRequestDict(TypedDict):
    workload_identity_token: str
    resource_credential_provider_name: str
    scopes: list[str]
    oauth2_flow: Oauth2FlowOrStr
    session_uri: NotRequired[str]
    resource_oauth2_return_url: NotRequired[str]
    force_authentication: NotRequired[bool]
    custom_parameters: NotRequired[dict[str, str]]
    custom_state: NotRequired[str]
    resources: NotRequired[list[str]]
    audiences: NotRequired[list[str]]
