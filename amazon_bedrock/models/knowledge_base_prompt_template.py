from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KnowledgeBasePromptTemplate(SdkBaseModel):
    text_prompt_template: Optional[str] = Field(default=UNSET, alias="textPromptTemplate")
    """The text of the prompt template."""


class KnowledgeBasePromptTemplateDict(TypedDict):
    text_prompt_template: NotRequired[str]
