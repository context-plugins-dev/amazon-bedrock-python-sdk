from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ClientSecretSourceVariantNfmcou(str, Enum):
    """The source type of the client secret. Use MANAGED if the secret is managed by the service, or EXTERNAL if you
    manage the secret yourself in Amazon Web Services Secrets Manager."""

    MANAGED = "MANAGED"
    EXTERNAL = "EXTERNAL"

    __str__ = str.__str__


ClientSecretSourceVariantNfmcouOrStr: TypeAlias = Annotated[
    ClientSecretSourceVariantNfmcou | str, open_enum_validator(ClientSecretSourceVariantNfmcou)
]
