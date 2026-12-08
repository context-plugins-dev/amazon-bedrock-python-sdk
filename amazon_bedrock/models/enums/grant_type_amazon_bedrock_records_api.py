from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GrantTypeAmazonBedrockRecordsApi(str, Enum):
    """The OAuth grant type. Currently only CLIENT_CREDENTIALS is supported."""

    CLIENT_CREDENTIALS = "CLIENT_CREDENTIALS"

    __str__ = str.__str__


GrantTypeAmazonBedrockRecordsApiOrStr: TypeAlias = Annotated[
    GrantTypeAmazonBedrockRecordsApi | str, open_enum_validator(GrantTypeAmazonBedrockRecordsApi)
]
