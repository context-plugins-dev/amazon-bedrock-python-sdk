from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ClientSecretSource(str, Enum):
    """The source type of the client secret for the Atlassian OAuth2 provider. Use MANAGED if the secret is managed by
    the service, or EXTERNAL if you manage the secret yourself in Amazon Web Services Secrets Manager."""

    MANAGED = "MANAGED"
    EXTERNAL = "EXTERNAL"

    __str__ = str.__str__


ClientSecretSourceOrStr: TypeAlias = Annotated[ClientSecretSource | str, open_enum_validator(ClientSecretSource)]
