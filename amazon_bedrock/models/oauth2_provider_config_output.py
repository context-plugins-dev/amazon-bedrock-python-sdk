from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .atlassian_oauth2_provider_config_output import (
    AtlassianOauth2ProviderConfigOutput,
    AtlassianOauth2ProviderConfigOutputDict,
)
from .custom_oauth2_provider_config_output import CustomOauth2ProviderConfigOutput, CustomOauth2ProviderConfigOutputDict
from .github_oauth2_provider_config_output import GithubOauth2ProviderConfigOutput, GithubOauth2ProviderConfigOutputDict
from .google_oauth2_provider_config_output import GoogleOauth2ProviderConfigOutput, GoogleOauth2ProviderConfigOutputDict
from .included_oauth2_provider_config_output import (
    IncludedOauth2ProviderConfigOutput,
    IncludedOauth2ProviderConfigOutputDict,
)
from .linkedin_oauth2_provider_config_output import (
    LinkedinOauth2ProviderConfigOutput,
    LinkedinOauth2ProviderConfigOutputDict,
)
from .microsoft_oauth2_provider_config_output import (
    MicrosoftOauth2ProviderConfigOutput,
    MicrosoftOauth2ProviderConfigOutputDict,
)
from .salesforce_oauth2_provider_config_output import (
    SalesforceOauth2ProviderConfigOutput,
    SalesforceOauth2ProviderConfigOutputDict,
)
from .slack_oauth2_provider_config_output import SlackOauth2ProviderConfigOutput, SlackOauth2ProviderConfigOutputDict


class Oauth2ProviderConfigOutput(SdkBaseModel):
    """Exactly one member is set."""

    custom_oauth2_provider_config: Optional[CustomOauth2ProviderConfigOutput] = Field(
        default=UNSET, alias="customOauth2ProviderConfig"
    )
    google_oauth2_provider_config: Optional[GoogleOauth2ProviderConfigOutput] = Field(
        default=UNSET, alias="googleOauth2ProviderConfig"
    )
    github_oauth2_provider_config: Optional[GithubOauth2ProviderConfigOutput] = Field(
        default=UNSET, alias="githubOauth2ProviderConfig"
    )
    slack_oauth2_provider_config: Optional[SlackOauth2ProviderConfigOutput] = Field(
        default=UNSET, alias="slackOauth2ProviderConfig"
    )
    salesforce_oauth2_provider_config: Optional[SalesforceOauth2ProviderConfigOutput] = Field(
        default=UNSET, alias="salesforceOauth2ProviderConfig"
    )
    microsoft_oauth2_provider_config: Optional[MicrosoftOauth2ProviderConfigOutput] = Field(
        default=UNSET, alias="microsoftOauth2ProviderConfig"
    )
    atlassian_oauth2_provider_config: Optional[AtlassianOauth2ProviderConfigOutput] = Field(
        default=UNSET, alias="atlassianOauth2ProviderConfig"
    )
    linkedin_oauth2_provider_config: Optional[LinkedinOauth2ProviderConfigOutput] = Field(
        default=UNSET, alias="linkedinOauth2ProviderConfig"
    )
    included_oauth2_provider_config: Optional[IncludedOauth2ProviderConfigOutput] = Field(
        default=UNSET, alias="includedOauth2ProviderConfig"
    )


class Oauth2ProviderConfigOutputDict(TypedDict):
    custom_oauth2_provider_config: NotRequired[CustomOauth2ProviderConfigOutputDict]
    google_oauth2_provider_config: NotRequired[GoogleOauth2ProviderConfigOutputDict]
    github_oauth2_provider_config: NotRequired[GithubOauth2ProviderConfigOutputDict]
    slack_oauth2_provider_config: NotRequired[SlackOauth2ProviderConfigOutputDict]
    salesforce_oauth2_provider_config: NotRequired[SalesforceOauth2ProviderConfigOutputDict]
    microsoft_oauth2_provider_config: NotRequired[MicrosoftOauth2ProviderConfigOutputDict]
    atlassian_oauth2_provider_config: NotRequired[AtlassianOauth2ProviderConfigOutputDict]
    linkedin_oauth2_provider_config: NotRequired[LinkedinOauth2ProviderConfigOutputDict]
    included_oauth2_provider_config: NotRequired[IncludedOauth2ProviderConfigOutputDict]
