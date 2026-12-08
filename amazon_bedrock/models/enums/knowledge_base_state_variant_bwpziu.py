from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KnowledgeBaseStateVariantBwpziu(str, Enum):
    """Specifies whether the agent uses the knowledge base or not when sending an InvokeAgent request."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


KnowledgeBaseStateVariantBwpziuOrStr: TypeAlias = Annotated[
    KnowledgeBaseStateVariantBwpziu | str, open_enum_validator(KnowledgeBaseStateVariantBwpziu)
]
