from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockKnowledgeBasesApi(str, Enum):
    """The type of data that the data source is converted into for the knowledge base. Choose MANAGED to create a
    managed knowledge base."""

    VECTOR = "VECTOR"
    KENDRA = "KENDRA"
    SQL = "SQL"
    MANAGED = "MANAGED"

    __str__ = str.__str__


TypeAmazonBedrockKnowledgeBasesApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockKnowledgeBasesApi | str, open_enum_validator(TypeAmazonBedrockKnowledgeBasesApi)
]
