from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockFoundationModelsApi(str, Enum):
    """Specifies whether a model version is available (ACTIVE) or deprecated (LEGACY."""

    ACTIVE = "ACTIVE"
    LEGACY = "LEGACY"

    __str__ = str.__str__


StatusAmazonBedrockFoundationModelsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockFoundationModelsApi | str, open_enum_validator(StatusAmazonBedrockFoundationModelsApi)
]
