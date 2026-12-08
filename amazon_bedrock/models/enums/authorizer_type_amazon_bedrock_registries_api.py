from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizerTypeAmazonBedrockRegistriesApi(str, Enum):
    """The type of authorizer used by the registry. This controls the authorization method for the Search and Invoke
    APIs used by consumers. CUSTOM_JWT - Authorize with a bearer token. AWS_IAM - Authorize with your Amazon Web
    Services IAM credentials."""

    CUSTOM_JWT = "CUSTOM_JWT"
    AWS_IAM = "AWS_IAM"

    __str__ = str.__str__


AuthorizerTypeAmazonBedrockRegistriesApiOrStr: TypeAlias = Annotated[
    AuthorizerTypeAmazonBedrockRegistriesApi | str, open_enum_validator(AuthorizerTypeAmazonBedrockRegistriesApi)
]
