from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.grant_type_amazon_bedrock_records_api import GrantTypeAmazonBedrockRecordsApiOrStr


class RegistryRecordOAuthCredentialProvider(SdkBaseModel):
    provider_arn: str = Field(alias="providerArn")
    """The Amazon Resource Name (ARN) of the OAuth credential provider resource."""

    grant_type: Optional[GrantTypeAmazonBedrockRecordsApiOrStr] = Field(default=UNSET, alias="grantType")
    """The OAuth grant type. Currently only CLIENT_CREDENTIALS is supported."""

    scopes: Optional[list[str]] = UNSET
    """The OAuth scopes to request during authentication."""

    custom_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="customParameters")
    """Additional custom parameters for the OAuth flow."""


class RegistryRecordOAuthCredentialProviderDict(TypedDict):
    provider_arn: str
    grant_type: NotRequired[GrantTypeAmazonBedrockRecordsApiOrStr]
    scopes: NotRequired[list[str]]
    custom_parameters: NotRequired[dict[str, str]]
