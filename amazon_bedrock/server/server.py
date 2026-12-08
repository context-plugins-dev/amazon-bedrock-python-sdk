from __future__ import annotations

from dataclasses import dataclass

from ..core import UrlTemplate
from .server_config import ServerConfig


@dataclass(frozen=True, slots=True)
class Server:
    config: ServerConfig

    def default(self, path: str) -> UrlTemplate:
        return self.config.default.resolve(path)

    def default_amazon_bedrock_actiongroups_api(self, path: str) -> UrlTemplate:
        return self.config.default_amazon_bedrock_actiongroups_api.resolve(path)

    def default_amazon_bedrock_advanced_prompt_optimization_jobs_api(self, path: str) -> UrlTemplate:
        return self.config.default_amazon_bedrock_advanced_prompt_optimization_jobs_api.resolve(path)

    def secondary(self, path: str) -> UrlTemplate:
        return self.config.secondary.resolve(path)

    def default_amazon_bedrock_async_invoke_api(self, path: str) -> UrlTemplate:
        return self.config.default_amazon_bedrock_async_invoke_api.resolve(path)

    def default_amazon_bedrock_blueprints_api(self, path: str) -> UrlTemplate:
        return self.config.default_amazon_bedrock_blueprints_api.resolve(path)

    def default_amazon_bedrock_browser_profiles_api(self, path: str) -> UrlTemplate:
        return self.config.default_amazon_bedrock_browser_profiles_api.resolve(path)

    def secondary_amazon_bedrock_operations_api(self, path: str) -> UrlTemplate:
        return self.config.secondary_amazon_bedrock_operations_api.resolve(path)
