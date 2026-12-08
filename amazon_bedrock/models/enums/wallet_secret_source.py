from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WalletSecretSource(str, Enum):
    """The source type of the wallet secret for the Coinbase Developer Platform. Use MANAGED if the secret is managed by
    the service, or EXTERNAL if you manage the secret yourself in Amazon Web Services Secrets Manager."""

    MANAGED = "MANAGED"
    EXTERNAL = "EXTERNAL"

    __str__ = str.__str__


WalletSecretSourceOrStr: TypeAlias = Annotated[WalletSecretSource | str, open_enum_validator(WalletSecretSource)]
