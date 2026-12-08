from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SchemaTypeGetDatasetResponse(str, Enum):
    """The schema type declared at create time. Immutable after creation."""

    AGENTCORE_EVALUATION_PREDEFINED_V1 = "AGENTCORE_EVALUATION_PREDEFINED_V1"
    AGENTCORE_EVALUATION_SIMULATED_V1 = "AGENTCORE_EVALUATION_SIMULATED_V1"
    THIRD_PARTY_EVALUATION_V1 = "THIRD_PARTY_EVALUATION_V1"

    __str__ = str.__str__


SchemaTypeGetDatasetResponseOrStr: TypeAlias = Annotated[
    SchemaTypeGetDatasetResponse | str, open_enum_validator(SchemaTypeGetDatasetResponse)
]
