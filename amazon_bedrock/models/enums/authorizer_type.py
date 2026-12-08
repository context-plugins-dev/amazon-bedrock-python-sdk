from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizerType(str, Enum):
    """The type of authorizer used by the gateway."""

    CUSTOM_JWT = "CUSTOM_JWT"
    AWS_IAM = "AWS_IAM"
    NONE = "NONE"
    AUTHENTICATE_ONLY = "AUTHENTICATE_ONLY"

    __str__ = str.__str__


AuthorizerTypeOrStr: TypeAlias = Annotated[AuthorizerType | str, open_enum_validator(AuthorizerType)]
