from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .chat_prompt_template_configuration import ChatPromptTemplateConfiguration, ChatPromptTemplateConfigurationDict
from .text_prompt_template_configuration import TextPromptTemplateConfiguration, TextPromptTemplateConfigurationDict


class PromptTemplateConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[TextPromptTemplateConfiguration] = UNSET
    chat: Optional[ChatPromptTemplateConfiguration] = UNSET


class PromptTemplateConfigurationDict(TypedDict):
    text: NotRequired[TextPromptTemplateConfigurationDict]
    chat: NotRequired[ChatPromptTemplateConfigurationDict]
