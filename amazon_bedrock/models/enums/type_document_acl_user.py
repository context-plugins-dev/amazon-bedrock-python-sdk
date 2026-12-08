from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDocumentAclUser(str, Enum):
    """The membership type indicating the scope of the user entry."""

    KNOWLEDGE_BASE = "KNOWLEDGE_BASE"
    DATA_SOURCE = "DATA_SOURCE"

    __str__ = str.__str__


TypeDocumentAclUserOrStr: TypeAlias = Annotated[TypeDocumentAclUser | str, open_enum_validator(TypeDocumentAclUser)]
