from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDocumentMetadata(str, Enum):
    """The type of the source source from which to add metadata."""

    IN_LINE_ATTRIBUTE = "IN_LINE_ATTRIBUTE"
    S3_LOCATION = "S3_LOCATION"

    __str__ = str.__str__


TypeDocumentMetadataOrStr: TypeAlias = Annotated[TypeDocumentMetadata | str, open_enum_validator(TypeDocumentMetadata)]
