from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataDeletionPolicyKnowledgebasesDatasourcesRequest(str, Enum):
    """The data deletion policy for the data source. You can set the data deletion policy to: DELETE: Deletes all data
    from your data source that’s converted into vector embeddings upon deletion of a knowledge base or data source
    resource. Note that the vector store itself is not deleted, only the data. This flag is ignored if an Amazon Web
    Services account is deleted. RETAIN: Retains all data from your data source that’s converted into vector embeddings
    upon deletion of a knowledge base or data source resource. Note that the vector store itself is not deleted if you
    delete a knowledge base or data s"""

    RETAIN = "RETAIN"
    DELETE = "DELETE"

    __str__ = str.__str__


DataDeletionPolicyKnowledgebasesDatasourcesRequestOrStr: TypeAlias = Annotated[
    DataDeletionPolicyKnowledgebasesDatasourcesRequest | str,
    open_enum_validator(DataDeletionPolicyKnowledgebasesDatasourcesRequest),
]
