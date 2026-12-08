from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTagsForResource(str, Enum):
    AMAZON_BEDROCK_KEYSTONE_RUNTIME_SERVICE_LIST_TAGS_FOR_RESOURCE = "AmazonBedrockKeystoneRuntimeService.ListTagsForResource"

    __str__ = str.__str__


XAmzTargetListTagsForResourceOrStr: TypeAlias = Annotated[
    XAmzTargetListTagsForResource | str, open_enum_validator(XAmzTargetListTagsForResource)
]
