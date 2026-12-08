from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DatasetsExamplesUpdateRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    examples: list[dict[str, Any]]
    """Examples to update. Each element is a JSON object containing a required exampleId field identifying the existing
    example, plus the replacement fields. Maximum 1000 examples per call."""


class DatasetsExamplesUpdateRequestDict(TypedDict):
    client_token: NotRequired[str]
    examples: list[dict[str, Any]]
