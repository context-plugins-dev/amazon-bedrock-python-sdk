from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetInvokeDataAutomationAsync(str, Enum):
    AMAZON_BEDROCK_KEYSTONE_RUNTIME_SERVICE_INVOKE_DATA_AUTOMATION_ASYNC = "AmazonBedrockKeystoneRuntimeService.InvokeDataAutomationAsync"

    __str__ = str.__str__


XAmzTargetInvokeDataAutomationAsyncOrStr: TypeAlias = Annotated[
    XAmzTargetInvokeDataAutomationAsync | str, open_enum_validator(XAmzTargetInvokeDataAutomationAsync)
]
