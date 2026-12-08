from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HarnessSkillGitAuth(SdkBaseModel):
    credential_arn: str = Field(alias="credentialArn")
    """The ARN of the credential in AgentCore Identity containing the password or personal access token."""

    username: Optional[str] = UNSET
    """Username for authentication. Defaults to 'oauth2' if not specified."""


class HarnessSkillGitAuthDict(TypedDict):
    credential_arn: str
    username: NotRequired[str]
