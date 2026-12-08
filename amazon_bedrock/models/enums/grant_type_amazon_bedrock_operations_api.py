from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GrantTypeAmazonBedrockOperationsApi(str, Enum):
    """Specifies the kind of credentials to use for authorization: CLIENT_CREDENTIALS - Authorization with a client ID
    and secret. AUTHORIZATION_CODE - Authorization with a token that is specific to an individual end user.
    TOKEN_EXCHANGE - Authorization using on-behalf-of token exchange. An inbound user token is exchanged for a
    downstream access token scoped to the target audience."""

    CLIENT_CREDENTIALS = "CLIENT_CREDENTIALS"
    AUTHORIZATION_CODE = "AUTHORIZATION_CODE"
    TOKEN_EXCHANGE = "TOKEN_EXCHANGE"

    __str__ = str.__str__


GrantTypeAmazonBedrockOperationsApiOrStr: TypeAlias = Annotated[
    GrantTypeAmazonBedrockOperationsApi | str, open_enum_validator(GrantTypeAmazonBedrockOperationsApi)
]
