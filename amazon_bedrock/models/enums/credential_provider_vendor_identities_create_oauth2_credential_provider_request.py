from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CredentialProviderVendorIdentitiesCreateOauth2CredentialProviderRequest(str, Enum):
    """The vendor of the OAuth2 credential provider. This specifies which OAuth2 implementation to use."""

    GOOGLE_OAUTH2 = "GoogleOauth2"
    GITHUB_OAUTH2 = "GithubOauth2"
    SLACK_OAUTH2 = "SlackOauth2"
    SALESFORCE_OAUTH2 = "SalesforceOauth2"
    MICROSOFT_OAUTH2 = "MicrosoftOauth2"
    CUSTOM_OAUTH2 = "CustomOauth2"
    ATLASSIAN_OAUTH2 = "AtlassianOauth2"
    LINKEDIN_OAUTH2 = "LinkedinOauth2"
    X_OAUTH2 = "XOauth2"
    OKTA_OAUTH2 = "OktaOauth2"
    ONE_LOGIN_OAUTH2 = "OneLoginOauth2"
    PING_ONE_OAUTH2 = "PingOneOauth2"
    FACEBOOK_OAUTH2 = "FacebookOauth2"
    YANDEX_OAUTH2 = "YandexOauth2"
    REDDIT_OAUTH2 = "RedditOauth2"
    ZOOM_OAUTH2 = "ZoomOauth2"
    TWITCH_OAUTH2 = "TwitchOauth2"
    SPOTIFY_OAUTH2 = "SpotifyOauth2"
    DROPBOX_OAUTH2 = "DropboxOauth2"
    NOTION_OAUTH2 = "NotionOauth2"
    HUBSPOT_OAUTH2 = "HubspotOauth2"
    CYBER_ARK_OAUTH2 = "CyberArkOauth2"
    FUSION_AUTH_OAUTH2 = "FusionAuthOauth2"
    AUTH0_OAUTH2 = "Auth0Oauth2"
    COGNITO_OAUTH2 = "CognitoOauth2"

    __str__ = str.__str__


CredentialProviderVendorIdentitiesCreateOauth2CredentialProviderRequestOrStr: TypeAlias = Annotated[
    CredentialProviderVendorIdentitiesCreateOauth2CredentialProviderRequest | str,
    open_enum_validator(CredentialProviderVendorIdentitiesCreateOauth2CredentialProviderRequest),
]
