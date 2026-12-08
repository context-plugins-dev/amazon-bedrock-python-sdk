from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProvisionModePaymentsManagersConnectorsRequest(str, Enum):
    """The provision mode for creating the payment connector. If you don't specify a value, the default is MANUAL.
    MANUAL - You provide the credential provider configurations directly. QUICK_CREATE - The service orchestrates OAuth
    consent and provisions the credential provider for you."""

    MANUAL = "MANUAL"
    QUICK_CREATE = "QUICK_CREATE"

    __str__ = str.__str__


ProvisionModePaymentsManagersConnectorsRequestOrStr: TypeAlias = Annotated[
    ProvisionModePaymentsManagersConnectorsRequest | str,
    open_enum_validator(ProvisionModePaymentsManagersConnectorsRequest),
]
