from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentTypePaymentsProcessPaymentRequest(str, Enum):
    """The type of payment to process."""

    CRYPTO_X402 = "CRYPTO_X402"
    MPP = "MPP"

    __str__ = str.__str__


PaymentTypePaymentsProcessPaymentRequestOrStr: TypeAlias = Annotated[
    PaymentTypePaymentsProcessPaymentRequest | str, open_enum_validator(PaymentTypePaymentsProcessPaymentRequest)
]
