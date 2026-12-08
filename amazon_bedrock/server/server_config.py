from __future__ import annotations

from typing import TypeAlias

from pydantic import BaseModel, ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UrlTemplate, param


class DefaultConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://bedrock-agentcore.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAmazonBedrockActiongroupsApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://bedrock-agent.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAmazonBedrockActiongroupsApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAmazonBedrockAdvancedPromptOptimizationJobsApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://bedrock.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAmazonBedrockAdvancedPromptOptimizationJobsApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class SecondaryConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://bedrock-agent-runtime.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class SecondaryConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAmazonBedrockAsyncInvokeApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://bedrock-runtime.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAmazonBedrockAsyncInvokeApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAmazonBedrockBlueprintsApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://bedrock-data-automation.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAmazonBedrockBlueprintsApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAmazonBedrockBrowserProfilesApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://bedrock-agentcore-control.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAmazonBedrockBrowserProfilesApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class SecondaryAmazonBedrockOperationsApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://bedrock-data-automation-runtime.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class SecondaryAmazonBedrockOperationsApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class ServerConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    default: DefaultConfig = Field(default_factory=DefaultConfig)
    default_amazon_bedrock_actiongroups_api: DefaultAmazonBedrockActiongroupsApiConfig = Field(
        default_factory=DefaultAmazonBedrockActiongroupsApiConfig
    )
    default_amazon_bedrock_advanced_prompt_optimization_jobs_api: (
        DefaultAmazonBedrockAdvancedPromptOptimizationJobsApiConfig
    ) = Field(default_factory=DefaultAmazonBedrockAdvancedPromptOptimizationJobsApiConfig)
    secondary: SecondaryConfig = Field(default_factory=SecondaryConfig)
    default_amazon_bedrock_async_invoke_api: DefaultAmazonBedrockAsyncInvokeApiConfig = Field(
        default_factory=DefaultAmazonBedrockAsyncInvokeApiConfig
    )
    default_amazon_bedrock_blueprints_api: DefaultAmazonBedrockBlueprintsApiConfig = Field(
        default_factory=DefaultAmazonBedrockBlueprintsApiConfig
    )
    default_amazon_bedrock_browser_profiles_api: DefaultAmazonBedrockBrowserProfilesApiConfig = Field(
        default_factory=DefaultAmazonBedrockBrowserProfilesApiConfig
    )
    secondary_amazon_bedrock_operations_api: SecondaryAmazonBedrockOperationsApiConfig = Field(
        default_factory=SecondaryAmazonBedrockOperationsApiConfig
    )

    @classmethod
    def coerce(cls, value: ServerConfigOrDict | None) -> ServerConfig:
        if isinstance(value, cls):
            return value
        return cls.model_validate(value if value is not None else {})


class ServerConfigDict(TypedDict):
    default: NotRequired[DefaultConfigDict]
    default_amazon_bedrock_actiongroups_api: NotRequired[DefaultAmazonBedrockActiongroupsApiConfigDict]
    default_amazon_bedrock_advanced_prompt_optimization_jobs_api: NotRequired[
        DefaultAmazonBedrockAdvancedPromptOptimizationJobsApiConfigDict
    ]
    secondary: NotRequired[SecondaryConfigDict]
    default_amazon_bedrock_async_invoke_api: NotRequired[DefaultAmazonBedrockAsyncInvokeApiConfigDict]
    default_amazon_bedrock_blueprints_api: NotRequired[DefaultAmazonBedrockBlueprintsApiConfigDict]
    default_amazon_bedrock_browser_profiles_api: NotRequired[DefaultAmazonBedrockBrowserProfilesApiConfigDict]
    secondary_amazon_bedrock_operations_api: NotRequired[SecondaryAmazonBedrockOperationsApiConfigDict]


ServerConfigOrDict: TypeAlias = ServerConfig | ServerConfigDict
