from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SpecificToolChoice(SdkBaseModel):
    name: str
    """The name of the tool that the model must request."""


class SpecificToolChoiceDict(TypedDict):
    name: str
