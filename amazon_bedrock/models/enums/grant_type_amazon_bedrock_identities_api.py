from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GrantTypeAmazonBedrockIdentitiesApi(str, Enum):
    """The grant type for the on-behalf-of token exchange."""

    TOKEN_EXCHANGE = "TOKEN_EXCHANGE"
    JWT_AUTHORIZATION_GRANT = "JWT_AUTHORIZATION_GRANT"

    __str__ = str.__str__


GrantTypeAmazonBedrockIdentitiesApiOrStr: TypeAlias = Annotated[
    GrantTypeAmazonBedrockIdentitiesApi | str, open_enum_validator(GrantTypeAmazonBedrockIdentitiesApi)
]
