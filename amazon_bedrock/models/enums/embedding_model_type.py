from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EmbeddingModelType(str, Enum):
    """Choose CUSTOM to provide your own Bedrock embedding model ARN. Choose MANAGED to use a service-managed embedding
    model."""

    CUSTOM = "CUSTOM"
    MANAGED = "MANAGED"

    __str__ = str.__str__


EmbeddingModelTypeOrStr: TypeAlias = Annotated[EmbeddingModelType | str, open_enum_validator(EmbeddingModelType)]
