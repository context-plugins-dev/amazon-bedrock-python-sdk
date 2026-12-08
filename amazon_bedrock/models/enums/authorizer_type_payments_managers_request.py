from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizerTypePaymentsManagersRequest(str, Enum):
    """The type of authorizer to use for the payment manager. CUSTOM_JWT - Authorize with a bearer token. AWS_IAM -
    Authorize with your Amazon Web Services IAM credentials."""

    CUSTOM_JWT = "CUSTOM_JWT"
    AWS_IAM = "AWS_IAM"

    __str__ = str.__str__


AuthorizerTypePaymentsManagersRequestOrStr: TypeAlias = Annotated[
    AuthorizerTypePaymentsManagersRequest | str, open_enum_validator(AuthorizerTypePaymentsManagersRequest)
]
