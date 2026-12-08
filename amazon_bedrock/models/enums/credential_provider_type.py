from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CredentialProviderType(str, Enum):
    """The type of credential provider. This field specifies which authentication method the gateway uses."""

    GATEWAY_IAM_ROLE = "GATEWAY_IAM_ROLE"
    OAUTH = "OAUTH"
    API_KEY = "API_KEY"
    CALLER_IAM_CREDENTIALS = "CALLER_IAM_CREDENTIALS"
    JWT_PASSTHROUGH = "JWT_PASSTHROUGH"

    __str__ = str.__str__


CredentialProviderTypeOrStr: TypeAlias = Annotated[
    CredentialProviderType | str, open_enum_validator(CredentialProviderType)
]
