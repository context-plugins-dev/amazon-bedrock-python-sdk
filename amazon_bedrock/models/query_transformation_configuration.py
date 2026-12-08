from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class QueryTransformationConfiguration(SdkBaseModel):
    type_: Literal["QUERY_DECOMPOSITION"] = Field(default="QUERY_DECOMPOSITION", alias="type")
    """The type of transformation to apply to the prompt."""


class QueryTransformationConfigurationDict(TypedDict):
    type_: Literal["QUERY_DECOMPOSITION"]
