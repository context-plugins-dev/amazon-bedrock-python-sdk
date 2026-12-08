from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReasoningConfiguration(SdkBaseModel):
    effort: Optional[str] = UNSET
    """The level of reasoning effort the model applies when generating a response. For supported values, see the model
    provider's documentation."""


class ReasoningConfigurationDict(TypedDict):
    effort: NotRequired[str]
