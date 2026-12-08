from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobType(str, Enum):
    """Specifies whether the evaluation job is automated or human-based."""

    HUMAN = "Human"
    AUTOMATED = "Automated"

    __str__ = str.__str__


JobTypeOrStr: TypeAlias = Annotated[JobType | str, open_enum_validator(JobType)]
