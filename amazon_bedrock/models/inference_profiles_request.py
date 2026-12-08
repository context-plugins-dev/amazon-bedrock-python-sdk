from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inference_profile_model_source import InferenceProfileModelSource, InferenceProfileModelSourceDict
from .tag_model import TagModel, TagModelDict


class InferenceProfilesRequest(SdkBaseModel):
    inference_profile_name: str = Field(alias="inferenceProfileName")
    """A name for the inference profile."""

    description: Optional[str] = UNSET
    """A description for the inference profile."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    model_source: InferenceProfileModelSource = Field(alias="modelSource")
    """Exactly one member is set."""

    tags: Optional[list[TagModel]] = UNSET
    """An array of objects, each of which contains a tag and its value. For more information, see Tagging resources in
    the Amazon Bedrock User Guide."""


class InferenceProfilesRequestDict(TypedDict):
    inference_profile_name: str
    description: NotRequired[str]
    client_request_token: NotRequired[str]
    model_source: InferenceProfileModelSourceDict
    tags: NotRequired[list[TagModelDict]]
