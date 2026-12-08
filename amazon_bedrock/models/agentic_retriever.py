from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retriever_configuration import RetrieverConfiguration, RetrieverConfigurationDict


class AgenticRetriever(SdkBaseModel):
    description: Optional[str] = UNSET
    """A description of the retriever's purpose."""

    configuration: RetrieverConfiguration
    """Exactly one member is set."""


class AgenticRetrieverDict(TypedDict):
    description: NotRequired[str]
    configuration: RetrieverConfigurationDict
