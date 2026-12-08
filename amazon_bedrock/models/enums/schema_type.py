from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SchemaType(str, Enum):
    """The schema type of the dataset."""

    AGENTCORE_EVALUATION_PREDEFINED_V1 = "AGENTCORE_EVALUATION_PREDEFINED_V1"
    AGENTCORE_EVALUATION_SIMULATED_V1 = "AGENTCORE_EVALUATION_SIMULATED_V1"
    THIRD_PARTY_EVALUATION_V1 = "THIRD_PARTY_EVALUATION_V1"

    __str__ = str.__str__


SchemaTypeOrStr: TypeAlias = Annotated[SchemaType | str, open_enum_validator(SchemaType)]
