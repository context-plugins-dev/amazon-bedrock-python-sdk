from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizerTypeGetGatewayResponse(str, Enum):
    """Authorizer type for the gateway."""

    CUSTOM_JWT = "CUSTOM_JWT"
    AWS_IAM = "AWS_IAM"
    NONE = "NONE"
    AUTHENTICATE_ONLY = "AUTHENTICATE_ONLY"

    __str__ = str.__str__


AuthorizerTypeGetGatewayResponseOrStr: TypeAlias = Annotated[
    AuthorizerTypeGetGatewayResponse | str, open_enum_validator(AuthorizerTypeGetGatewayResponse)
]
