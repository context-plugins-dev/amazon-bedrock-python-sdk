from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BasicAuth(SdkBaseModel):
    secret_arn: str = Field(alias="secretArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret containing proxy credentials.
    The secret must be a JSON object with username and password string fields that meet validation requirements. The
    caller must have secretsmanager:GetSecretValue permission for this ARN. Example secret format: {"username":
    "proxy_user", "password": "secure_password"}"""


class BasicAuthDict(TypedDict):
    secret_arn: str
