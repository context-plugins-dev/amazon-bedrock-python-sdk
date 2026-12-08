from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentRuntimePromptTemplate(SdkBaseModel):
    text_prompt_template: Optional[str] = Field(default=UNSET, alias="textPromptTemplate")
    """The template for the prompt that's sent to the model for response generation. You can include prompt
    placeholders, which become replaced before the prompt is sent to the model to provide instructions and context to
    the model. In addition, you can include XML tags to delineate meaningful sections of the prompt template. For more
    information, see the following resources: Knowledge base prompt templates Use XML tags with Anthropic Claude
    models"""


class BedrockAgentRuntimePromptTemplateDict(TypedDict):
    text_prompt_template: NotRequired[str]
