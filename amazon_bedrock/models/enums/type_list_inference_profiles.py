from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeListInferenceProfiles(str, Enum):
    SYSTEM_DEFINED = "SYSTEM_DEFINED"
    APPLICATION = "APPLICATION"

    __str__ = str.__str__


TypeListInferenceProfilesOrStr: TypeAlias = Annotated[
    TypeListInferenceProfiles | str, open_enum_validator(TypeListInferenceProfiles)
]
