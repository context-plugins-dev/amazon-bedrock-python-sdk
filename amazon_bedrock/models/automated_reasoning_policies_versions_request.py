from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class AutomatedReasoningPoliciesVersionsRequest(SdkBaseModel):
    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error."""

    last_updated_definition_hash: str = Field(alias="lastUpdatedDefinitionHash")
    """The hash of the current policy definition used as a concurrency token to ensure the policy hasn't been modified
    since you last retrieved it."""

    tags: Optional[list[TagModel]] = UNSET
    """A list of tags to associate with the policy version."""


class AutomatedReasoningPoliciesVersionsRequestDict(TypedDict):
    client_request_token: NotRequired[str]
    last_updated_definition_hash: str
    tags: NotRequired[list[TagModelDict]]
