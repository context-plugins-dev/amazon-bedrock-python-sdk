from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRetrieveAndGenerateConfiguration(str, Enum):
    """The type of resource that contains your data for retrieving information and generating responses. If you choose
    to use EXTERNAL_SOURCES, then currently only Claude 3 Sonnet models for knowledge bases are supported."""

    KNOWLEDGE_BASE = "KNOWLEDGE_BASE"
    EXTERNAL_SOURCES = "EXTERNAL_SOURCES"

    __str__ = str.__str__


TypeRetrieveAndGenerateConfigurationOrStr: TypeAlias = Annotated[
    TypeRetrieveAndGenerateConfiguration | str, open_enum_validator(TypeRetrieveAndGenerateConfiguration)
]
