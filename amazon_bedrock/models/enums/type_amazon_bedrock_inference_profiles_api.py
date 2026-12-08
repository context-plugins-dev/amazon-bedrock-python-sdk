from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockInferenceProfilesApi(str, Enum):
    """The type of the inference profile. The following types are possible: SYSTEM_DEFINED – The inference profile is
    defined by Amazon Bedrock. You can route inference requests across regions with these inference profiles.
    APPLICATION – The inference profile was created by a user. This type of inference profile can track metrics and
    costs when invoking the model in it. The inference profile may route requests to one or multiple regions."""

    SYSTEM_DEFINED = "SYSTEM_DEFINED"
    APPLICATION = "APPLICATION"

    __str__ = str.__str__


TypeAmazonBedrockInferenceProfilesApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockInferenceProfilesApi | str, open_enum_validator(TypeAmazonBedrockInferenceProfilesApi)
]
