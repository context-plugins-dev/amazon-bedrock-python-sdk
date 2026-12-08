from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockKnowledgeBasesApi(str, Enum):
    """The status of the knowledge base. The following statuses are possible: CREATING – The knowledge base is being
    created. ACTIVE – The knowledge base is ready to be queried. DELETING – The knowledge base is being deleted.
    UPDATING – The knowledge base is being updated. FAILED – The knowledge base API operation failed."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    UPDATING = "UPDATING"
    FAILED = "FAILED"
    DELETE_UNSUCCESSFUL = "DELETE_UNSUCCESSFUL"
    UPDATE_UNSUCCESSFUL = "UPDATE_UNSUCCESSFUL"

    __str__ = str.__str__


StatusAmazonBedrockKnowledgeBasesApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockKnowledgeBasesApi | str, open_enum_validator(StatusAmazonBedrockKnowledgeBasesApi)
]
