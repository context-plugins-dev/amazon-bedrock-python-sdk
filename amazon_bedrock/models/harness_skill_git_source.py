from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_skill_git_auth import HarnessSkillGitAuth, HarnessSkillGitAuthDict


class HarnessSkillGitSource(SdkBaseModel):
    url: str
    """The HTTPS URL of the git repository."""

    path: Optional[str] = UNSET
    """Subdirectory within the repository containing the skill."""

    auth: Optional[HarnessSkillGitAuth] = UNSET


class HarnessSkillGitSourceDict(TypedDict):
    url: str
    path: NotRequired[str]
    auth: NotRequired[HarnessSkillGitAuthDict]
