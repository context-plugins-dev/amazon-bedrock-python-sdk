from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRetrievalResultLocation(str, Enum):
    """The type of data source location."""

    S3 = "S3"
    WEB = "WEB"
    CONFLUENCE = "CONFLUENCE"
    SALESFORCE = "SALESFORCE"
    SHAREPOINT = "SHAREPOINT"
    CUSTOM = "CUSTOM"
    KENDRA = "KENDRA"
    SQL = "SQL"
    ONEDRIVE = "ONEDRIVE"
    GOOGLEDRIVE = "GOOGLEDRIVE"

    __str__ = str.__str__


TypeRetrievalResultLocationOrStr: TypeAlias = Annotated[
    TypeRetrievalResultLocation | str, open_enum_validator(TypeRetrievalResultLocation)
]
