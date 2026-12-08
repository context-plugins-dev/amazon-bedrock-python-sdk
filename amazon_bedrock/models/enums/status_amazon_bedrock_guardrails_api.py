from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockGuardrailsApi(str, Enum):
    """The status of the guardrail."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    VERSIONING = "VERSIONING"
    READY = "READY"
    FAILED = "FAILED"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusAmazonBedrockGuardrailsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockGuardrailsApi | str, open_enum_validator(StatusAmazonBedrockGuardrailsApi)
]
