from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizerTypeGatewaysRequest(str, Enum):
    """The type of authorizer to use for the gateway. CUSTOM_JWT - Authorize with a bearer token. AWS_IAM - Authorize
    with your Amazon Web Services IAM credentials. NONE - No authorization"""

    CUSTOM_JWT = "CUSTOM_JWT"
    AWS_IAM = "AWS_IAM"
    NONE = "NONE"
    AUTHENTICATE_ONLY = "AUTHENTICATE_ONLY"

    __str__ = str.__str__


AuthorizerTypeGatewaysRequestOrStr: TypeAlias = Annotated[
    AuthorizerTypeGatewaysRequest | str, open_enum_validator(AuthorizerTypeGatewaysRequest)
]
