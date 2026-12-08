from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourcepolicyRequestPutResourcePolicy(SdkBaseModel):
    policy: str
    """The JSON-formatted resource policy to associate with the knowledge base."""

    expected_revision_id: Optional[str] = Field(default=UNSET, alias="expectedRevisionId")
    """The expected revision identifier of the resource policy. Use this to prevent conflicts when multiple users update
    the same policy concurrently. Specify the revisionId from the most recent GetResourcePolicy or PutResourcePolicy
    response."""


class ResourcepolicyRequestPutResourcePolicyDict(TypedDict):
    policy: str
    expected_revision_id: NotRequired[str]
