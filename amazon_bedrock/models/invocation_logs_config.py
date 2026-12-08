from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invocation_log_source import InvocationLogSource, InvocationLogSourceDict
from .request_metadata_filters import RequestMetadataFilters, RequestMetadataFiltersDict


class InvocationLogsConfig(SdkBaseModel):
    use_prompt_response: Optional[bool] = Field(default=UNSET, alias="usePromptResponse")
    """Whether to use the model's response for training, or just the prompt. The default value is False."""

    invocation_log_source: InvocationLogSource = Field(alias="invocationLogSource")
    """Exactly one member is set."""

    request_metadata_filters: Optional[RequestMetadataFilters] = Field(default=UNSET, alias="requestMetadataFilters")
    """Exactly one member is set."""


class InvocationLogsConfigDict(TypedDict):
    use_prompt_response: NotRequired[bool]
    invocation_log_source: InvocationLogSourceDict
    request_metadata_filters: NotRequired[RequestMetadataFiltersDict]
