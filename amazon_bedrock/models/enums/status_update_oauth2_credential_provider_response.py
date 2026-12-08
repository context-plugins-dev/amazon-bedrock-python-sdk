from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateOauth2CredentialProviderResponse(str, Enum):
    """The current status of the updated OAuth2 credential provider."""

    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    READY = "READY"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusUpdateOauth2CredentialProviderResponseOrStr: TypeAlias = Annotated[
    StatusUpdateOauth2CredentialProviderResponse | str,
    open_enum_validator(StatusUpdateOauth2CredentialProviderResponse),
]
