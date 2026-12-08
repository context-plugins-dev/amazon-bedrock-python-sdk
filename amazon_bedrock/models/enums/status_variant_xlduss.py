from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantXlduss(str, Enum):
    """The current status of the browser profile."""

    READY = "READY"
    DELETING = "DELETING"
    DELETED = "DELETED"
    SAVING = "SAVING"

    __str__ = str.__str__


StatusVariantXldussOrStr: TypeAlias = Annotated[StatusVariantXlduss | str, open_enum_validator(StatusVariantXlduss)]
