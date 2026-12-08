from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SchemaTypeDatasetsRequest(str, Enum):
    """Versioned schema type governing the structure of examples. Immutable after creation."""

    AGENTCORE_EVALUATION_PREDEFINED_V1 = "AGENTCORE_EVALUATION_PREDEFINED_V1"
    AGENTCORE_EVALUATION_SIMULATED_V1 = "AGENTCORE_EVALUATION_SIMULATED_V1"
    THIRD_PARTY_EVALUATION_V1 = "THIRD_PARTY_EVALUATION_V1"

    __str__ = str.__str__


SchemaTypeDatasetsRequestOrStr: TypeAlias = Annotated[
    SchemaTypeDatasetsRequest | str, open_enum_validator(SchemaTypeDatasetsRequest)
]
