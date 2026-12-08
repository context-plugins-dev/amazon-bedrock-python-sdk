from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEqualsAmazonBedrockProvisionedModelThroughputApi(str, Enum):
    CREATING = "Creating"
    IN_SERVICE = "InService"
    UPDATING = "Updating"
    FAILED = "Failed"

    __str__ = str.__str__


StatusEqualsAmazonBedrockProvisionedModelThroughputApiOrStr: TypeAlias = Annotated[
    StatusEqualsAmazonBedrockProvisionedModelThroughputApi | str,
    open_enum_validator(StatusEqualsAmazonBedrockProvisionedModelThroughputApi),
]
