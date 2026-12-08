from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RerankingModelTypeAmazonBedrockOperationsApi(str, Enum):
    """The type of reranking model to use. CUSTOM uses a specified model, MANAGED uses the service default. If not
    specified, defaults to MANAGED for managed embedding knowledge bases and NONE for custom embedding knowledge
    bases."""

    CUSTOM = "CUSTOM"
    MANAGED = "MANAGED"
    NONE = "NONE"

    __str__ = str.__str__


RerankingModelTypeAmazonBedrockOperationsApiOrStr: TypeAlias = Annotated[
    RerankingModelTypeAmazonBedrockOperationsApi | str,
    open_enum_validator(RerankingModelTypeAmazonBedrockOperationsApi),
]
