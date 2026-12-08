from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KmsKeySourceType(SdkBaseModel):
    kms_key_arn: str = Field(alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to sign the JWT client assertion. The key must be an
    asymmetric key with key usage SIGN_VERIFY and a key spec compatible with the configured signing algorithm."""


class KmsKeySourceTypeDict(TypedDict):
    kms_key_arn: str
