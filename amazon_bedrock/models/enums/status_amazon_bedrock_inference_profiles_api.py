from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonBedrockInferenceProfilesApi(str, Enum):
    """The status of the inference profile. ACTIVE means that the inference profile is ready to be used."""

    ACTIVE = "ACTIVE"

    __str__ = str.__str__


StatusAmazonBedrockInferenceProfilesApiOrStr: TypeAlias = Annotated[
    StatusAmazonBedrockInferenceProfilesApi | str, open_enum_validator(StatusAmazonBedrockInferenceProfilesApi)
]
