from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FailureMode(str, Enum):
    """The failure mode that determines how the gateway handles requests when Amazon Web Services WAF is unreachable or
    times out. Valid values include: FAIL_CLOSE - The gateway blocks requests when Amazon Web Services WAF cannot be
    evaluated. FAIL_OPEN - The gateway allows requests when Amazon Web Services WAF cannot be evaluated."""

    FAIL_CLOSE = "FAIL_CLOSE"
    FAIL_OPEN = "FAIL_OPEN"

    __str__ = str.__str__


FailureModeOrStr: TypeAlias = Annotated[FailureMode | str, open_enum_validator(FailureMode)]
