from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_generation_context import QueryGenerationContext, QueryGenerationContextDict


class QueryGenerationConfiguration(SdkBaseModel):
    execution_timeout_seconds: Optional[int] = Field(default=UNSET, alias="executionTimeoutSeconds")
    """The time after which query generation will time out."""

    generation_context: Optional[QueryGenerationContext] = Field(default=UNSET, alias="generationContext")


class QueryGenerationConfigurationDict(TypedDict):
    execution_timeout_seconds: NotRequired[int]
    generation_context: NotRequired[QueryGenerationContextDict]
