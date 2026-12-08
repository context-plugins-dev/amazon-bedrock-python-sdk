from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDataAutomationStatus(str, Enum):
    AMAZON_BEDROCK_KEYSTONE_RUNTIME_SERVICE_GET_DATA_AUTOMATION_STATUS = "AmazonBedrockKeystoneRuntimeService.GetDataAutomationStatus"

    __str__ = str.__str__


XAmzTargetGetDataAutomationStatusOrStr: TypeAlias = Annotated[
    XAmzTargetGetDataAutomationStatus | str, open_enum_validator(XAmzTargetGetDataAutomationStatus)
]
