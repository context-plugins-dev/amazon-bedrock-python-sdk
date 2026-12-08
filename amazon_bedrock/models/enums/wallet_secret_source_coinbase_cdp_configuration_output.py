from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WalletSecretSourceCoinbaseCdpConfigurationOutput(str, Enum):
    """The source type of the wallet secret. Either MANAGED if the secret is managed by the service, or EXTERNAL if
    managed by the user in Amazon Web Services Secrets Manager."""

    MANAGED = "MANAGED"
    EXTERNAL = "EXTERNAL"

    __str__ = str.__str__


WalletSecretSourceCoinbaseCdpConfigurationOutputOrStr: TypeAlias = Annotated[
    WalletSecretSourceCoinbaseCdpConfigurationOutput | str,
    open_enum_validator(WalletSecretSourceCoinbaseCdpConfigurationOutput),
]
