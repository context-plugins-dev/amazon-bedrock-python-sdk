from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentType(str, Enum):
    """The type of payment processed."""

    CRYPTO_X402 = "CRYPTO_X402"
    MPP = "MPP"

    __str__ = str.__str__


PaymentTypeOrStr: TypeAlias = Annotated[PaymentType | str, open_enum_validator(PaymentType)]
