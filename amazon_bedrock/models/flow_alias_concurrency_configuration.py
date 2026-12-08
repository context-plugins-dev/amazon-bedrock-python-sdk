from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_flow_alias_concurrency_configuration import TypeFlowAliasConcurrencyConfigurationOrStr


class FlowAliasConcurrencyConfiguration(SdkBaseModel):
    type_: TypeFlowAliasConcurrencyConfigurationOrStr = Field(alias="type")
    """The type of concurrency to use for parallel node execution. Specify one of the following options: Automatic -
    Amazon Bedrock determines which nodes can be executed in parallel based on the flow definition and its dependencies.
    Manual - You specify which nodes can be executed in parallel."""

    max_concurrency: Optional[int] = Field(default=UNSET, alias="maxConcurrency")
    """The maximum number of nodes that can be executed concurrently in the flow."""


class FlowAliasConcurrencyConfigurationDict(TypedDict):
    type_: TypeFlowAliasConcurrencyConfigurationOrStr
    max_concurrency: NotRequired[int]
