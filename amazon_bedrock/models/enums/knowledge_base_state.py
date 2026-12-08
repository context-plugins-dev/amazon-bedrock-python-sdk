from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KnowledgeBaseState(str, Enum):
    """Specifies whether to use the knowledge base or not when sending an InvokeAgent request."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


KnowledgeBaseStateOrStr: TypeAlias = Annotated[KnowledgeBaseState | str, open_enum_validator(KnowledgeBaseState)]
