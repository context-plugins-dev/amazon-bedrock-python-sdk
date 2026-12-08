from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SecretAmazonBedrockOperationsApi(str, Enum):
    API_KEY = "API_KEY"
    WALLET_SECRET = "WALLET_SECRET"

    __str__ = str.__str__


SecretAmazonBedrockOperationsApiOrStr: TypeAlias = Annotated[
    SecretAmazonBedrockOperationsApi | str, open_enum_validator(SecretAmazonBedrockOperationsApi)
]
