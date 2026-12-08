from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizerTypePaymentsManagersRequestUpdatePaymentManager(str, Enum):
    """The updated authorizer type for the payment manager."""

    CUSTOM_JWT = "CUSTOM_JWT"
    AWS_IAM = "AWS_IAM"

    __str__ = str.__str__


AuthorizerTypePaymentsManagersRequestUpdatePaymentManagerOrStr: TypeAlias = Annotated[
    AuthorizerTypePaymentsManagersRequestUpdatePaymentManager | str,
    open_enum_validator(AuthorizerTypePaymentsManagersRequestUpdatePaymentManager),
]
