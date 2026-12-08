from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizerTypeUpdatePaymentManagerResponse(str, Enum):
    """The type of authorizer for the updated payment manager."""

    CUSTOM_JWT = "CUSTOM_JWT"
    AWS_IAM = "AWS_IAM"

    __str__ = str.__str__


AuthorizerTypeUpdatePaymentManagerResponseOrStr: TypeAlias = Annotated[
    AuthorizerTypeUpdatePaymentManagerResponse | str, open_enum_validator(AuthorizerTypeUpdatePaymentManagerResponse)
]
