from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EmbeddingDataType(str, Enum):
    """The data type for the vectors when using a model to convert text into vector embeddings. The model must support
    the specified data type for vector embeddings. Floating-point (float32) is the default data type, and is supported
    by most models for vector embeddings. See Supported embeddings models for information on the available models and
    their vector data types."""

    FLOAT32 = "FLOAT32"
    BINARY = "BINARY"

    __str__ = str.__str__


EmbeddingDataTypeOrStr: TypeAlias = Annotated[EmbeddingDataType | str, open_enum_validator(EmbeddingDataType)]
