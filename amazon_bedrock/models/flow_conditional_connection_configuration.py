from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FlowConditionalConnectionConfiguration(SdkBaseModel):
    condition: str
    """The condition that triggers this connection. For more information about how to write conditions, see the
    Condition node type in the Node types topic in the Amazon Bedrock User Guide."""


class FlowConditionalConnectionConfigurationDict(TypedDict):
    condition: str
