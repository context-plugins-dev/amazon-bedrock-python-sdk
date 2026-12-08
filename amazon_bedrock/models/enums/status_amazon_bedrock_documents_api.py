from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockDocumentsApi(str, Enum):
    """The ingestion status of the document. The following statuses are possible: STARTING – You submitted the ingestion
    job containing the document. PENDING – The document is waiting to be ingested. IN_PROGRESS – The document is being
    ingested. INDEXED – The document was successfully indexed. PARTIALLY_INDEXED – The document was partially indexed.
    METADATA_PARTIALLY_INDEXED – You submitted metadata for an existing document and it was partially indexed.
    METADATA_UPDATE_FAILED – You submitted a metadata update for an existing document but it failed. FAILED – The
    document failed to be ingested. NOT_FOU"""

    INDEXED = "INDEXED"
    PARTIALLY_INDEXED = "PARTIALLY_INDEXED"
    PENDING = "PENDING"
    FAILED = "FAILED"
    METADATA_PARTIALLY_INDEXED = "METADATA_PARTIALLY_INDEXED"
    METADATA_UPDATE_FAILED = "METADATA_UPDATE_FAILED"
    IGNORED = "IGNORED"
    NOT_FOUND = "NOT_FOUND"
    STARTING = "STARTING"
    IN_PROGRESS = "IN_PROGRESS"
    DELETING = "DELETING"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"

    __str__ = str.__str__


StatusAmazonBedrockDocumentsApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockDocumentsApi | str, open_enum_validator(StatusAmazonBedrockDocumentsApi)
]
