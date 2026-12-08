from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkModeAmazonBedrockCodeInterpretersApi(str, Enum):
    """The network mode for the code interpreter. This field specifies how the code interpreter connects to the
    network."""

    PUBLIC = "PUBLIC"
    SANDBOX = "SANDBOX"
    VPC = "VPC"

    __str__ = str.__str__


NetworkModeAmazonBedrockCodeInterpretersApiOrStr: TypeAlias = Annotated[
    NetworkModeAmazonBedrockCodeInterpretersApi | str, open_enum_validator(NetworkModeAmazonBedrockCodeInterpretersApi)
]
