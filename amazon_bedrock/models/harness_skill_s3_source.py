from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HarnessSkillS3Source(SdkBaseModel):
    uri: str
    """The S3 URI pointing to the skill directory (e.g., s3://bucket/skills/my-skill/)."""


class HarnessSkillS3SourceDict(TypedDict):
    uri: str
