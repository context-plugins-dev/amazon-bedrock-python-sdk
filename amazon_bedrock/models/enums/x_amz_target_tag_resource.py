from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTagResource(str, Enum):
    AMAZON_BEDROCK_KEYSTONE_RUNTIME_SERVICE_TAG_RESOURCE = "AmazonBedrockKeystoneRuntimeService.TagResource"

    __str__ = str.__str__


XAmzTargetTagResourceOrStr: TypeAlias = Annotated[
    XAmzTargetTagResource | str, open_enum_validator(XAmzTargetTagResource)
]
