from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FailureModeAmazonBedrockHarnessesApi(str, Enum):
    """The behavior when the Lambda function times out, returns an error, or returns an invalid response. The default is
    DENY."""

    ALLOW = "allow"
    DENY = "deny"

    __str__ = str.__str__


FailureModeAmazonBedrockHarnessesApiOrStr: TypeAlias = Annotated[
    FailureModeAmazonBedrockHarnessesApi | str, open_enum_validator(FailureModeAmazonBedrockHarnessesApi)
]
