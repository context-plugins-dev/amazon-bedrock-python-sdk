from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.ab_tests import AbTests
from .apis.actiongroups import Actiongroups
from .apis.advanced_prompt_optimization_jobs import AdvancedPromptOptimizationJobs
from .apis.agentaliases import Agentaliases
from .apis.agentcollaborators import Agentcollaborators
from .apis.agents import Agents
from .apis.agentversions import Agentversions
from .apis.aliases import Aliases
from .apis.async_invoke import AsyncInvoke
from .apis.automated_reasoning_policies import AutomatedReasoningPolicies
from .apis.blueprints import Blueprints
from .apis.browser_profiles import BrowserProfiles
from .apis.browsers import Browsers
from .apis.build_workflows import BuildWorkflows
from .apis.capacity_providers import CapacityProviders
from .apis.code_interpreters import CodeInterpreters
from .apis.configuration_bundles import ConfigurationBundles
from .apis.connectors import Connectors
from .apis.converse import Converse
from .apis.custom_models import CustomModels
from .apis.data_automation_libraries import DataAutomationLibraries
from .apis.data_automation_projects import DataAutomationProjects
from .apis.data_sources import DataSources
from .apis.datasets import Datasets
from .apis.documents import Documents
from .apis.endpoints import Endpoints
from .apis.enforcedguardrailsconfiguration import Enforcedguardrailsconfiguration
from .apis.evaluation_jobs import EvaluationJobs
from .apis.evaluations import Evaluations
from .apis.evaluators import Evaluators
from .apis.events import Events
from .apis.examples import Examples
from .apis.executions import Executions
from .apis.flows import Flows
from .apis.foundation_models import FoundationModels
from .apis.gateways import Gateways
from .apis.guardrails import Guardrails
from .apis.harnesses import Harnesses
from .apis.identities import Identities
from .apis.imported_models import ImportedModels
from .apis.inference import Inference
from .apis.inference_profiles import InferenceProfiles
from .apis.ingestionjobs import Ingestionjobs
from .apis.invocations import Invocations
from .apis.invocationsteps import Invocationsteps
from .apis.knowledge_bases import KnowledgeBases
from .apis.library_ingestion_jobs import LibraryIngestionJobs
from .apis.logging import Logging
from .apis.marketplace_model import MarketplaceModel
from .apis.memories import Memories
from .apis.memoryrecords import Memoryrecords
from .apis.model_copy_jobs import ModelCopyJobs
from .apis.model_customization import ModelCustomization
from .apis.model_import_jobs import ModelImportJobs
from .apis.online_evaluation_configs import OnlineEvaluationConfigs
from .apis.operations import Operations
from .apis.payments import Payments
from .apis.policies import Policies
from .apis.policy_engines import PolicyEngines
from .apis.policy_generations import PolicyGenerations
from .apis.prompt_routers import PromptRouters
from .apis.prompts import Prompts
from .apis.provisioned_model_throughput import ProvisionedModelThroughput
from .apis.provisioned_throughput import ProvisionedThroughput
from .apis.rate_limits import RateLimits
from .apis.recommendations import Recommendations
from .apis.records import Records
from .apis.registries import Registries
from .apis.resource_policy import ResourcePolicy
from .apis.retrievalinstructions import Retrievalinstructions
from .apis.rules import Rules
from .apis.runtime_endpoints import RuntimeEndpoints
from .apis.runtimes import Runtimes
from .apis.sessions import Sessions
from .apis.stop import Stop
from .apis.targets import Targets
from .apis.test_cases import TestCases
from .apis.versions import Versions
from .apis.vpcconfigurations import Vpcconfigurations
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonBedrockClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonBedrockClient(BaseAmazonBedrockClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonBedrockClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_BEDROCK_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def ab_tests(self) -> AbTests:
        return AbTests(self._raw_client, self._server, self._auth)

    @cached_property
    def actiongroups(self) -> Actiongroups:
        return Actiongroups(self._raw_client, self._server, self._auth)

    @cached_property
    def advanced_prompt_optimization_jobs(self) -> AdvancedPromptOptimizationJobs:
        return AdvancedPromptOptimizationJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def agentaliases(self) -> Agentaliases:
        return Agentaliases(self._raw_client, self._server, self._auth)

    @cached_property
    def agentcollaborators(self) -> Agentcollaborators:
        return Agentcollaborators(self._raw_client, self._server, self._auth)

    @cached_property
    def agents(self) -> Agents:
        return Agents(self._raw_client, self._server, self._auth)

    @cached_property
    def agentversions(self) -> Agentversions:
        return Agentversions(self._raw_client, self._server, self._auth)

    @cached_property
    def aliases(self) -> Aliases:
        return Aliases(self._raw_client, self._server, self._auth)

    @cached_property
    def async_invoke(self) -> AsyncInvoke:
        return AsyncInvoke(self._raw_client, self._server, self._auth)

    @cached_property
    def automated_reasoning_policies(self) -> AutomatedReasoningPolicies:
        return AutomatedReasoningPolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def blueprints(self) -> Blueprints:
        return Blueprints(self._raw_client, self._server, self._auth)

    @cached_property
    def browser_profiles(self) -> BrowserProfiles:
        return BrowserProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def browsers(self) -> Browsers:
        return Browsers(self._raw_client, self._server, self._auth)

    @cached_property
    def build_workflows(self) -> BuildWorkflows:
        return BuildWorkflows(self._raw_client, self._server, self._auth)

    @cached_property
    def capacity_providers(self) -> CapacityProviders:
        return CapacityProviders(self._raw_client, self._server, self._auth)

    @cached_property
    def code_interpreters(self) -> CodeInterpreters:
        return CodeInterpreters(self._raw_client, self._server, self._auth)

    @cached_property
    def configuration_bundles(self) -> ConfigurationBundles:
        return ConfigurationBundles(self._raw_client, self._server, self._auth)

    @cached_property
    def connectors(self) -> Connectors:
        return Connectors(self._raw_client, self._server, self._auth)

    @cached_property
    def converse(self) -> Converse:
        return Converse(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_models(self) -> CustomModels:
        return CustomModels(self._raw_client, self._server, self._auth)

    @cached_property
    def data_automation_libraries(self) -> DataAutomationLibraries:
        return DataAutomationLibraries(self._raw_client, self._server, self._auth)

    @cached_property
    def data_automation_projects(self) -> DataAutomationProjects:
        return DataAutomationProjects(self._raw_client, self._server, self._auth)

    @cached_property
    def data_sources(self) -> DataSources:
        return DataSources(self._raw_client, self._server, self._auth)

    @cached_property
    def datasets(self) -> Datasets:
        return Datasets(self._raw_client, self._server, self._auth)

    @cached_property
    def documents(self) -> Documents:
        return Documents(self._raw_client, self._server, self._auth)

    @cached_property
    def endpoints(self) -> Endpoints:
        return Endpoints(self._raw_client, self._server, self._auth)

    @cached_property
    def enforcedguardrailsconfiguration(self) -> Enforcedguardrailsconfiguration:
        return Enforcedguardrailsconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def evaluation_jobs(self) -> EvaluationJobs:
        return EvaluationJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def evaluations(self) -> Evaluations:
        return Evaluations(self._raw_client, self._server, self._auth)

    @cached_property
    def evaluators(self) -> Evaluators:
        return Evaluators(self._raw_client, self._server, self._auth)

    @cached_property
    def events(self) -> Events:
        return Events(self._raw_client, self._server, self._auth)

    @cached_property
    def examples(self) -> Examples:
        return Examples(self._raw_client, self._server, self._auth)

    @cached_property
    def executions(self) -> Executions:
        return Executions(self._raw_client, self._server, self._auth)

    @cached_property
    def flows(self) -> Flows:
        return Flows(self._raw_client, self._server, self._auth)

    @cached_property
    def foundation_models(self) -> FoundationModels:
        return FoundationModels(self._raw_client, self._server, self._auth)

    @cached_property
    def gateways(self) -> Gateways:
        return Gateways(self._raw_client, self._server, self._auth)

    @cached_property
    def guardrails(self) -> Guardrails:
        return Guardrails(self._raw_client, self._server, self._auth)

    @cached_property
    def harnesses(self) -> Harnesses:
        return Harnesses(self._raw_client, self._server, self._auth)

    @cached_property
    def identities(self) -> Identities:
        return Identities(self._raw_client, self._server, self._auth)

    @cached_property
    def imported_models(self) -> ImportedModels:
        return ImportedModels(self._raw_client, self._server, self._auth)

    @cached_property
    def inference(self) -> Inference:
        return Inference(self._raw_client, self._server, self._auth)

    @cached_property
    def inference_profiles(self) -> InferenceProfiles:
        return InferenceProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def ingestionjobs(self) -> Ingestionjobs:
        return Ingestionjobs(self._raw_client, self._server, self._auth)

    @cached_property
    def invocations(self) -> Invocations:
        return Invocations(self._raw_client, self._server, self._auth)

    @cached_property
    def invocationsteps(self) -> Invocationsteps:
        return Invocationsteps(self._raw_client, self._server, self._auth)

    @cached_property
    def knowledge_bases(self) -> KnowledgeBases:
        return KnowledgeBases(self._raw_client, self._server, self._auth)

    @cached_property
    def library_ingestion_jobs(self) -> LibraryIngestionJobs:
        return LibraryIngestionJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def logging(self) -> Logging:
        return Logging(self._raw_client, self._server, self._auth)

    @cached_property
    def marketplace_model(self) -> MarketplaceModel:
        return MarketplaceModel(self._raw_client, self._server, self._auth)

    @cached_property
    def memories(self) -> Memories:
        return Memories(self._raw_client, self._server, self._auth)

    @cached_property
    def memoryrecords(self) -> Memoryrecords:
        return Memoryrecords(self._raw_client, self._server, self._auth)

    @cached_property
    def model_copy_jobs(self) -> ModelCopyJobs:
        return ModelCopyJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def model_customization(self) -> ModelCustomization:
        return ModelCustomization(self._raw_client, self._server, self._auth)

    @cached_property
    def model_import_jobs(self) -> ModelImportJobs:
        return ModelImportJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def online_evaluation_configs(self) -> OnlineEvaluationConfigs:
        return OnlineEvaluationConfigs(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def payments(self) -> Payments:
        return Payments(self._raw_client, self._server, self._auth)

    @cached_property
    def policies(self) -> Policies:
        return Policies(self._raw_client, self._server, self._auth)

    @cached_property
    def policy_engines(self) -> PolicyEngines:
        return PolicyEngines(self._raw_client, self._server, self._auth)

    @cached_property
    def policy_generations(self) -> PolicyGenerations:
        return PolicyGenerations(self._raw_client, self._server, self._auth)

    @cached_property
    def prompt_routers(self) -> PromptRouters:
        return PromptRouters(self._raw_client, self._server, self._auth)

    @cached_property
    def prompts(self) -> Prompts:
        return Prompts(self._raw_client, self._server, self._auth)

    @cached_property
    def provisioned_model_throughput(self) -> ProvisionedModelThroughput:
        return ProvisionedModelThroughput(self._raw_client, self._server, self._auth)

    @cached_property
    def provisioned_throughput(self) -> ProvisionedThroughput:
        return ProvisionedThroughput(self._raw_client, self._server, self._auth)

    @cached_property
    def rate_limits(self) -> RateLimits:
        return RateLimits(self._raw_client, self._server, self._auth)

    @cached_property
    def recommendations(self) -> Recommendations:
        return Recommendations(self._raw_client, self._server, self._auth)

    @cached_property
    def records(self) -> Records:
        return Records(self._raw_client, self._server, self._auth)

    @cached_property
    def registries(self) -> Registries:
        return Registries(self._raw_client, self._server, self._auth)

    @cached_property
    def resource_policy(self) -> ResourcePolicy:
        return ResourcePolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def retrievalinstructions(self) -> Retrievalinstructions:
        return Retrievalinstructions(self._raw_client, self._server, self._auth)

    @cached_property
    def rules(self) -> Rules:
        return Rules(self._raw_client, self._server, self._auth)

    @cached_property
    def runtime_endpoints(self) -> RuntimeEndpoints:
        return RuntimeEndpoints(self._raw_client, self._server, self._auth)

    @cached_property
    def runtimes(self) -> Runtimes:
        return Runtimes(self._raw_client, self._server, self._auth)

    @cached_property
    def sessions(self) -> Sessions:
        return Sessions(self._raw_client, self._server, self._auth)

    @cached_property
    def stop(self) -> Stop:
        return Stop(self._raw_client, self._server, self._auth)

    @cached_property
    def targets(self) -> Targets:
        return Targets(self._raw_client, self._server, self._auth)

    @cached_property
    def test_cases(self) -> TestCases:
        return TestCases(self._raw_client, self._server, self._auth)

    @cached_property
    def versions(self) -> Versions:
        return Versions(self._raw_client, self._server, self._auth)

    @cached_property
    def vpcconfigurations(self) -> Vpcconfigurations:
        return Vpcconfigurations(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonBedrockClient
