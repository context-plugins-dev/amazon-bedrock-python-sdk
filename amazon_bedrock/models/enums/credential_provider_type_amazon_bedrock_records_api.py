from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CredentialProviderTypeAmazonBedrockRecordsApi(str, Enum):
    """The type of credential provider. OAUTH - OAuth-based authentication. IAM - Amazon Web Services IAM-based
    authentication using SigV4 signing."""

    OAUTH = "OAUTH"
    IAM = "IAM"

    __str__ = str.__str__


CredentialProviderTypeAmazonBedrockRecordsApiOrStr: TypeAlias = Annotated[
    CredentialProviderTypeAmazonBedrockRecordsApi | str,
    open_enum_validator(CredentialProviderTypeAmazonBedrockRecordsApi),
]
