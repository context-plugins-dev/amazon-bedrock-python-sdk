from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_skill_aws_skills_source import HarnessSkillAwsSkillsSource, HarnessSkillAwsSkillsSourceDict
from .harness_skill_git_source import HarnessSkillGitSource, HarnessSkillGitSourceDict
from .harness_skill_s3_source import HarnessSkillS3Source, HarnessSkillS3SourceDict


class HarnessSkill(SdkBaseModel):
    """Exactly one member is set."""

    path: Optional[str] = UNSET
    """The filesystem path to the skill definition."""

    s3: Optional[HarnessSkillS3Source] = UNSET
    git: Optional[HarnessSkillGitSource] = UNSET
    aws_skills: Optional[HarnessSkillAwsSkillsSource] = Field(default=UNSET, alias="awsSkills")


class HarnessSkillDict(TypedDict):
    path: NotRequired[str]
    s3: NotRequired[HarnessSkillS3SourceDict]
    git: NotRequired[HarnessSkillGitSourceDict]
    aws_skills: NotRequired[HarnessSkillAwsSkillsSourceDict]
