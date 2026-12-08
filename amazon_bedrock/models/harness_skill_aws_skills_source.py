from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HarnessSkillAwsSkillsSource(SdkBaseModel):
    paths: Optional[list[str]] = UNSET
    """Optionally filter allowed skills with glob syntax, e.g., ['core-skills/*']."""


class HarnessSkillAwsSkillsSourceDict(TypedDict):
    paths: NotRequired[list[str]]
