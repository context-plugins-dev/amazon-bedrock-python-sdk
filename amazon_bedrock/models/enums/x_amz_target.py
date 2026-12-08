from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    AMAZON_BEDROCK_KEYSTONE_RUNTIME_SERVICE_INVOKE_DATA_AUTOMATION = "AmazonBedrockKeystoneRuntimeService.InvokeDataAutomation"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
