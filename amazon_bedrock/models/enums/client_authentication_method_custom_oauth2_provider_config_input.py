from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ClientAuthenticationMethodCustomOauth2ProviderConfigInput(str, Enum):
    """The client authentication method to use when authenticating with the token endpoint."""

    CLIENT_SECRET_BASIC = "CLIENT_SECRET_BASIC"
    CLIENT_SECRET_POST = "CLIENT_SECRET_POST"
    AWS_IAM_ID_TOKEN_JWT = "AWS_IAM_ID_TOKEN_JWT"
    PRIVATE_KEY_JWT = "PRIVATE_KEY_JWT"

    __str__ = str.__str__


ClientAuthenticationMethodCustomOauth2ProviderConfigInputOrStr: TypeAlias = Annotated[
    ClientAuthenticationMethodCustomOauth2ProviderConfigInput | str,
    open_enum_validator(ClientAuthenticationMethodCustomOauth2ProviderConfigInput),
]
