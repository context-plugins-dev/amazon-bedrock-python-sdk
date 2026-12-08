from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreated(str, Enum):
    """Job Status."""

    CREATED = "Created"
    IN_PROGRESS = "InProgress"
    SUCCESS = "Success"
    SERVICE_ERROR = "ServiceError"
    CLIENT_ERROR = "ClientError"

    __str__ = str.__str__


StatusCreatedOrStr: TypeAlias = Annotated[StatusCreated | str, open_enum_validator(StatusCreated)]
