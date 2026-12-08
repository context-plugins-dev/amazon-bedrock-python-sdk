from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizerTypeAmazonBedrockPaymentsApi(str, Enum):
    """The type of authorizer for the created payment manager."""

    CUSTOM_JWT = "CUSTOM_JWT"
    AWS_IAM = "AWS_IAM"

    __str__ = str.__str__


AuthorizerTypeAmazonBedrockPaymentsApiOrStr: TypeAlias = Annotated[
    AuthorizerTypeAmazonBedrockPaymentsApi | str, open_enum_validator(AuthorizerTypeAmazonBedrockPaymentsApi)
]
