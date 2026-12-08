from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputScope(str, Enum):
    """Specifies the scope of the output that you get in the response. Set to FULL to return the entire output,
    including any detected and non-detected entries in the response for enhanced debugging. Note that the full output
    scope doesn't apply to word filters or regex in sensitive information filters. It does apply to all other filtering
    policies, including sensitive information with filters that can detect personally identifiable information (PII)."""

    INTERVENTIONS = "INTERVENTIONS"
    FULL = "FULL"

    __str__ = str.__str__


OutputScopeOrStr: TypeAlias = Annotated[OutputScope | str, open_enum_validator(OutputScope)]
