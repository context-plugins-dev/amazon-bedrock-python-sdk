from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InferenceConnectorSource(SdkBaseModel):
    connector_id: str = Field(alias="connectorId")
    """The identifier for the inference connector (for example, bedrock-mantle, openai, or anthropic)."""


class InferenceConnectorSourceDict(TypedDict):
    connector_id: str
