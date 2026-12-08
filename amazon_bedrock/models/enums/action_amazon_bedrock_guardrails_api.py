from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionAmazonBedrockGuardrailsApi(str, Enum):
    """The configured guardrail action when PII entity is detected."""

    BLOCK = "BLOCK"
    ANONYMIZE = "ANONYMIZE"
    NONE = "NONE"

    __str__ = str.__str__


ActionAmazonBedrockGuardrailsApiOrStr: TypeAlias = Annotated[
    ActionAmazonBedrockGuardrailsApi | str, open_enum_validator(ActionAmazonBedrockGuardrailsApi)
]
