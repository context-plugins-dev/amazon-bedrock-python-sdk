from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.grant_type_amazon_bedrock_identities_api import GrantTypeAmazonBedrockIdentitiesApiOrStr
from .on_behalf_of_authentication_config import OnBehalfOfAuthenticationConfig, OnBehalfOfAuthenticationConfigDict
from .token_exchange_grant_type_config_type import (
    TokenExchangeGrantTypeConfigType,
    TokenExchangeGrantTypeConfigTypeDict,
)


class OnBehalfOfTokenExchangeConfigType(SdkBaseModel):
    grant_type: GrantTypeAmazonBedrockIdentitiesApiOrStr = Field(alias="grantType")
    """The grant type for the on-behalf-of token exchange."""

    token_exchange_grant_type_config: Optional[TokenExchangeGrantTypeConfigType] = Field(
        default=UNSET, alias="tokenExchangeGrantTypeConfig"
    )
    on_behalf_of_authentication_config: Optional[OnBehalfOfAuthenticationConfig] = Field(
        default=UNSET, alias="onBehalfOfAuthenticationConfig"
    )


class OnBehalfOfTokenExchangeConfigTypeDict(TypedDict):
    grant_type: GrantTypeAmazonBedrockIdentitiesApiOrStr
    token_exchange_grant_type_config: NotRequired[TokenExchangeGrantTypeConfigTypeDict]
    on_behalf_of_authentication_config: NotRequired[OnBehalfOfAuthenticationConfigDict]
