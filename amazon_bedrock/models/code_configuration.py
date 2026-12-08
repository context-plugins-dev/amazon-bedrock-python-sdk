from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .code_amazon_bedrock_runtimes_api import CodeAmazonBedrockRuntimesApi, CodeAmazonBedrockRuntimesApiDict
from .enums.runtime_amazon_bedrock_runtimes_api import RuntimeAmazonBedrockRuntimesApiOrStr


class CodeConfiguration(SdkBaseModel):
    code: CodeAmazonBedrockRuntimesApi
    """Exactly one member is set."""

    runtime: RuntimeAmazonBedrockRuntimesApiOrStr
    """The runtime environment for executing the agent code. Specify the programming language and version to use for the
    agent runtime. For valid values, see the list of supported runtimes."""

    entry_point: list[str] = Field(alias="entryPoint")
    """The entry point for the code execution, specifying the function or method that should be invoked when the code
    runs."""


class CodeConfigurationDict(TypedDict):
    code: CodeAmazonBedrockRuntimesApiDict
    runtime: RuntimeAmazonBedrockRuntimesApiOrStr
    entry_point: list[str]
