from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizerTypeVariantXpcycl(str, Enum):
    """The type of authorizer used by the payment manager. CUSTOM_JWT - Authorize with a bearer token. AWS_IAM -
    Authorize with your Amazon Web Services IAM credentials."""

    CUSTOM_JWT = "CUSTOM_JWT"
    AWS_IAM = "AWS_IAM"

    __str__ = str.__str__


AuthorizerTypeVariantXpcyclOrStr: TypeAlias = Annotated[
    AuthorizerTypeVariantXpcycl | str, open_enum_validator(AuthorizerTypeVariantXpcycl)
]
