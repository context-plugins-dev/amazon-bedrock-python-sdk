from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApiKeySecretSource(str, Enum):
    """The source type of the API key secret for the Coinbase Developer Platform. Use MANAGED if the secret is managed
    by the service, or EXTERNAL if you manage the secret yourself in Amazon Web Services Secrets Manager."""

    MANAGED = "MANAGED"
    EXTERNAL = "EXTERNAL"

    __str__ = str.__str__


ApiKeySecretSourceOrStr: TypeAlias = Annotated[ApiKeySecretSource | str, open_enum_validator(ApiKeySecretSource)]
