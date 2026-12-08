from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sage_maker_endpoint import SageMakerEndpoint, SageMakerEndpointDict


class EndpointConfig(SdkBaseModel):
    """Exactly one member is set."""

    sage_maker: Optional[SageMakerEndpoint] = Field(default=UNSET, alias="sageMaker")


class EndpointConfigDict(TypedDict):
    sage_maker: NotRequired[SageMakerEndpointDict]
