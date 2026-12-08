from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LexFlowNodeConfiguration(SdkBaseModel):
    bot_alias_arn: str = Field(alias="botAliasArn")
    """The Amazon Resource Name (ARN) of the Amazon Lex bot alias to invoke."""

    locale_id: str = Field(alias="localeId")
    """The Region to invoke the Amazon Lex bot in."""


class LexFlowNodeConfigurationDict(TypedDict):
    bot_alias_arn: str
    locale_id: str
