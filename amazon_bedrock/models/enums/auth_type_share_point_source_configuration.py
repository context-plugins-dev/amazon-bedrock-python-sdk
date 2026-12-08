from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthTypeSharePointSourceConfiguration(str, Enum):
    """The supported authentication type to authenticate and connect to your SharePoint site/sites."""

    OAUTH2_CLIENT_CREDENTIALS = "OAUTH2_CLIENT_CREDENTIALS"
    OAUTH2_SHAREPOINT_APP_ONLY_CLIENT_CREDENTIALS = "OAUTH2_SHAREPOINT_APP_ONLY_CLIENT_CREDENTIALS"

    __str__ = str.__str__


AuthTypeSharePointSourceConfigurationOrStr: TypeAlias = Annotated[
    AuthTypeSharePointSourceConfiguration | str, open_enum_validator(AuthTypeSharePointSourceConfiguration)
]
