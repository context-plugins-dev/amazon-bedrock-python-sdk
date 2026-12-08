from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ClientAuthenticationMethod(str, Enum):
    """The client authentication method used when authenticating with the token endpoint."""

    CLIENT_SECRET_BASIC = "CLIENT_SECRET_BASIC"
    CLIENT_SECRET_POST = "CLIENT_SECRET_POST"
    AWS_IAM_ID_TOKEN_JWT = "AWS_IAM_ID_TOKEN_JWT"
    PRIVATE_KEY_JWT = "PRIVATE_KEY_JWT"

    __str__ = str.__str__


ClientAuthenticationMethodOrStr: TypeAlias = Annotated[
    ClientAuthenticationMethod | str, open_enum_validator(ClientAuthenticationMethod)
]
