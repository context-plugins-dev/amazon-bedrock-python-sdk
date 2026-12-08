from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionBedrockAgentRuntimeGuardrailPiiEntityFilter(str, Enum):
    """The action of the Guardrail filter to identify and remove PII."""

    BLOCKED = "BLOCKED"
    ANONYMIZED = "ANONYMIZED"

    __str__ = str.__str__


ActionBedrockAgentRuntimeGuardrailPiiEntityFilterOrStr: TypeAlias = Annotated[
    ActionBedrockAgentRuntimeGuardrailPiiEntityFilter | str,
    open_enum_validator(ActionBedrockAgentRuntimeGuardrailPiiEntityFilter),
]
