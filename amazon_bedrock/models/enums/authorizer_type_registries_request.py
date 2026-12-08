from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizerTypeRegistriesRequest(str, Enum):
    """The type of authorizer to use for the registry. This controls the authorization method for the Search and Invoke
    APIs used by consumers, and does not affect the standard CRUDL APIs for registry and registry record management used
    by administrators. CUSTOM_JWT - Authorize with a bearer token. AWS_IAM - Authorize with your Amazon Web Services IAM
    credentials."""

    CUSTOM_JWT = "CUSTOM_JWT"
    AWS_IAM = "AWS_IAM"

    __str__ = str.__str__


AuthorizerTypeRegistriesRequestOrStr: TypeAlias = Annotated[
    AuthorizerTypeRegistriesRequest | str, open_enum_validator(AuthorizerTypeRegistriesRequest)
]
