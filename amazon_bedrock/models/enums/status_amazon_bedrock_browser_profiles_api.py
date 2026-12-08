from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockBrowserProfilesApi(str, Enum):
    """The current status of the browser profile. Possible values include READY, SAVING, DELETING, and DELETED."""

    READY = "READY"
    DELETING = "DELETING"
    DELETED = "DELETED"
    SAVING = "SAVING"

    __str__ = str.__str__


StatusAmazonBedrockBrowserProfilesApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockBrowserProfilesApi | str, open_enum_validator(StatusAmazonBedrockBrowserProfilesApi)
]
