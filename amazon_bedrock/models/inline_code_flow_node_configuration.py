from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InlineCodeFlowNodeConfiguration(SdkBaseModel):
    code: str
    """The code that's executed in your inline code node. The code can access input data from previous nodes in the
    flow, perform operations on that data, and produce output that can be used by other nodes in your flow. The code
    must be valid in the programming language that you specify."""

    language: Literal["Python_3"] = "Python_3"
    """The programming language used by your inline code node. The code must be valid in the programming language that
    you specify. Currently, only Python 3 (Python_3) is supported."""


class InlineCodeFlowNodeConfigurationDict(TypedDict):
    code: str
    language: Literal["Python_3"]
