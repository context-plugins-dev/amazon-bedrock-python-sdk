from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .atlassian_oauth2_provider_config_input import (
    AtlassianOauth2ProviderConfigInput,
    AtlassianOauth2ProviderConfigInputDict,
)
from .custom_oauth2_provider_config_input import CustomOauth2ProviderConfigInput, CustomOauth2ProviderConfigInputDict
from .github_oauth2_provider_config_input import GithubOauth2ProviderConfigInput, GithubOauth2ProviderConfigInputDict
from .google_oauth2_provider_config_input import GoogleOauth2ProviderConfigInput, GoogleOauth2ProviderConfigInputDict
from .included_oauth2_provider_config_input import (
    IncludedOauth2ProviderConfigInput,
    IncludedOauth2ProviderConfigInputDict,
)
from .linkedin_oauth2_provider_config_input import (
    LinkedinOauth2ProviderConfigInput,
    LinkedinOauth2ProviderConfigInputDict,
)
from .microsoft_oauth2_provider_config_input import (
    MicrosoftOauth2ProviderConfigInput,
    MicrosoftOauth2ProviderConfigInputDict,
)
from .salesforce_oauth2_provider_config_input import (
    SalesforceOauth2ProviderConfigInput,
    SalesforceOauth2ProviderConfigInputDict,
)
from .slack_oauth2_provider_config_input import SlackOauth2ProviderConfigInput, SlackOauth2ProviderConfigInputDict


class Oauth2ProviderConfigInput(SdkBaseModel):
    """Exactly one member is set."""

    custom_oauth2_provider_config: Optional[CustomOauth2ProviderConfigInput] = Field(
        default=UNSET, alias="customOauth2ProviderConfig"
    )
    google_oauth2_provider_config: Optional[GoogleOauth2ProviderConfigInput] = Field(
        default=UNSET, alias="googleOauth2ProviderConfig"
    )
    github_oauth2_provider_config: Optional[GithubOauth2ProviderConfigInput] = Field(
        default=UNSET, alias="githubOauth2ProviderConfig"
    )
    slack_oauth2_provider_config: Optional[SlackOauth2ProviderConfigInput] = Field(
        default=UNSET, alias="slackOauth2ProviderConfig"
    )
    salesforce_oauth2_provider_config: Optional[SalesforceOauth2ProviderConfigInput] = Field(
        default=UNSET, alias="salesforceOauth2ProviderConfig"
    )
    microsoft_oauth2_provider_config: Optional[MicrosoftOauth2ProviderConfigInput] = Field(
        default=UNSET, alias="microsoftOauth2ProviderConfig"
    )
    atlassian_oauth2_provider_config: Optional[AtlassianOauth2ProviderConfigInput] = Field(
        default=UNSET, alias="atlassianOauth2ProviderConfig"
    )
    linkedin_oauth2_provider_config: Optional[LinkedinOauth2ProviderConfigInput] = Field(
        default=UNSET, alias="linkedinOauth2ProviderConfig"
    )
    included_oauth2_provider_config: Optional[IncludedOauth2ProviderConfigInput] = Field(
        default=UNSET, alias="includedOauth2ProviderConfig"
    )


class Oauth2ProviderConfigInputDict(TypedDict):
    custom_oauth2_provider_config: NotRequired[CustomOauth2ProviderConfigInputDict]
    google_oauth2_provider_config: NotRequired[GoogleOauth2ProviderConfigInputDict]
    github_oauth2_provider_config: NotRequired[GithubOauth2ProviderConfigInputDict]
    slack_oauth2_provider_config: NotRequired[SlackOauth2ProviderConfigInputDict]
    salesforce_oauth2_provider_config: NotRequired[SalesforceOauth2ProviderConfigInputDict]
    microsoft_oauth2_provider_config: NotRequired[MicrosoftOauth2ProviderConfigInputDict]
    atlassian_oauth2_provider_config: NotRequired[AtlassianOauth2ProviderConfigInputDict]
    linkedin_oauth2_provider_config: NotRequired[LinkedinOauth2ProviderConfigInputDict]
    included_oauth2_provider_config: NotRequired[IncludedOauth2ProviderConfigInputDict]
