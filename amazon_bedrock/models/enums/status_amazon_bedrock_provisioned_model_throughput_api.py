from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockProvisionedModelThroughputApi(str, Enum):
    """The status of the Provisioned Throughput."""

    CREATING = "Creating"
    IN_SERVICE = "InService"
    UPDATING = "Updating"
    FAILED = "Failed"

    __str__ = str.__str__


StatusAmazonBedrockProvisionedModelThroughputApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockProvisionedModelThroughputApi | str,
    open_enum_validator(StatusAmazonBedrockProvisionedModelThroughputApi),
]
