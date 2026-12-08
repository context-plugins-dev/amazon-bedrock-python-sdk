from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApiKeySecretSourceVariantTbooux(str, Enum):
    """The source type of the API key secret. Either MANAGED if the secret is managed by the service, or EXTERNAL if
    managed by the user in Amazon Web Services Secrets Manager."""

    MANAGED = "MANAGED"
    EXTERNAL = "EXTERNAL"

    __str__ = str.__str__


ApiKeySecretSourceVariantTboouxOrStr: TypeAlias = Annotated[
    ApiKeySecretSourceVariantTbooux | str, open_enum_validator(ApiKeySecretSourceVariantTbooux)
]
