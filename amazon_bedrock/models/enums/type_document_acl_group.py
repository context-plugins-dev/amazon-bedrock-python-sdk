from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDocumentAclGroup(str, Enum):
    """The membership type indicating the scope of the group entry."""

    KNOWLEDGE_BASE = "KNOWLEDGE_BASE"
    DATA_SOURCE = "DATA_SOURCE"

    __str__ = str.__str__


TypeDocumentAclGroupOrStr: TypeAlias = Annotated[TypeDocumentAclGroup | str, open_enum_validator(TypeDocumentAclGroup)]
