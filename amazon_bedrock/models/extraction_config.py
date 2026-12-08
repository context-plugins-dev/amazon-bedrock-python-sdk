from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExtractionConfig(SdkBaseModel):
    namespace_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="namespaceVariables")
    """A map of namespaceKeys to their values. The service substitutes these values into namespaceTemplates during
    long-term memory extraction to control namespace hierarchy."""


class ExtractionConfigDict(TypedDict):
    namespace_variables: NotRequired[dict[str, str]]
