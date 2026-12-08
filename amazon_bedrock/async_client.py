from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.ab_tests import AsyncAbTests
from .apis.actiongroups import AsyncActiongroups
from .apis.advanced_prompt_optimization_jobs import AsyncAdvancedPromptOptimizationJobs
from .apis.agentaliases import AsyncAgentaliases
from .apis.agentcollaborators import AsyncAgentcollaborators
from .apis.agents import AsyncAgents
from .apis.agentversions import AsyncAgentversions
from .apis.aliases import AsyncAliases
from .apis.async_invoke import AsyncAsyncInvoke
from .apis.automated_reasoning_policies import AsyncAutomatedReasoningPolicies
from .apis.blueprints import AsyncBlueprints
from .apis.browser_profiles import AsyncBrowserProfiles
from .apis.browsers import AsyncBrowsers
from .apis.build_workflows import AsyncBuildWorkflows
from .apis.capacity_providers import AsyncCapacityProviders
from .apis.code_interpreters import AsyncCodeInterpreters
from .apis.configuration_bundles import AsyncConfigurationBundles
from .apis.connectors import AsyncConnectors
from .apis.converse import AsyncConverse
from .apis.custom_models import AsyncCustomModels
from .apis.data_automation_libraries import AsyncDataAutomationLibraries
from .apis.data_automation_projects import AsyncDataAutomationProjects
from .apis.data_sources import AsyncDataSources
from .apis.datasets import AsyncDatasets
from .apis.documents import AsyncDocuments
from .apis.endpoints import AsyncEndpoints
from .apis.enforcedguardrailsconfiguration import AsyncEnforcedguardrailsconfiguration
from .apis.evaluation_jobs import AsyncEvaluationJobs
from .apis.evaluations import AsyncEvaluations
from .apis.evaluators import AsyncEvaluators
from .apis.events import AsyncEvents
from .apis.examples import AsyncExamples
from .apis.executions import AsyncExecutions
from .apis.flows import AsyncFlows
from .apis.foundation_models import AsyncFoundationModels
from .apis.gateways import AsyncGateways
from .apis.guardrails import AsyncGuardrails
from .apis.harnesses import AsyncHarnesses
from .apis.identities import AsyncIdentities
from .apis.imported_models import AsyncImportedModels
from .apis.inference import AsyncInference
from .apis.inference_profiles import AsyncInferenceProfiles
from .apis.ingestionjobs import AsyncIngestionjobs
from .apis.invocations import AsyncInvocations
from .apis.invocationsteps import AsyncInvocationsteps
from .apis.knowledge_bases import AsyncKnowledgeBases
from .apis.library_ingestion_jobs import AsyncLibraryIngestionJobs
from .apis.logging import AsyncLogging
from .apis.marketplace_model import AsyncMarketplaceModel
from .apis.memories import AsyncMemories
from .apis.memoryrecords import AsyncMemoryrecords
from .apis.model_copy_jobs import AsyncModelCopyJobs
from .apis.model_customization import AsyncModelCustomization
from .apis.model_import_jobs import AsyncModelImportJobs
from .apis.online_evaluation_configs import AsyncOnlineEvaluationConfigs
from .apis.operations import AsyncOperations
from .apis.payments import AsyncPayments
from .apis.policies import AsyncPolicies
from .apis.policy_engines import AsyncPolicyEngines
from .apis.policy_generations import AsyncPolicyGenerations
from .apis.prompt_routers import AsyncPromptRouters
from .apis.prompts import AsyncPrompts
from .apis.provisioned_model_throughput import AsyncProvisionedModelThroughput
from .apis.provisioned_throughput import AsyncProvisionedThroughput
from .apis.rate_limits import AsyncRateLimits
from .apis.recommendations import AsyncRecommendations
from .apis.records import AsyncRecords
from .apis.registries import AsyncRegistries
from .apis.resource_policy import AsyncResourcePolicy
from .apis.retrievalinstructions import AsyncRetrievalinstructions
from .apis.rules import AsyncRules
from .apis.runtime_endpoints import AsyncRuntimeEndpoints
from .apis.runtimes import AsyncRuntimes
from .apis.sessions import AsyncSessions
from .apis.stop import AsyncStop
from .apis.targets import AsyncTargets
from .apis.test_cases import AsyncTestCases
from .apis.versions import AsyncVersions
from .apis.vpcconfigurations import AsyncVpcconfigurations
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonBedrockClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonBedrockClient(BaseAmazonBedrockClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def ab_tests(self) -> AsyncAbTests:
        return AsyncAbTests(self._raw_client, self._server, self._auth)

    @cached_property
    def actiongroups(self) -> AsyncActiongroups:
        return AsyncActiongroups(self._raw_client, self._server, self._auth)

    @cached_property
    def advanced_prompt_optimization_jobs(self) -> AsyncAdvancedPromptOptimizationJobs:
        return AsyncAdvancedPromptOptimizationJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def agentaliases(self) -> AsyncAgentaliases:
        return AsyncAgentaliases(self._raw_client, self._server, self._auth)

    @cached_property
    def agentcollaborators(self) -> AsyncAgentcollaborators:
        return AsyncAgentcollaborators(self._raw_client, self._server, self._auth)

    @cached_property
    def agents(self) -> AsyncAgents:
        return AsyncAgents(self._raw_client, self._server, self._auth)

    @cached_property
    def agentversions(self) -> AsyncAgentversions:
        return AsyncAgentversions(self._raw_client, self._server, self._auth)

    @cached_property
    def aliases(self) -> AsyncAliases:
        return AsyncAliases(self._raw_client, self._server, self._auth)

    @cached_property
    def async_invoke(self) -> AsyncAsyncInvoke:
        return AsyncAsyncInvoke(self._raw_client, self._server, self._auth)

    @cached_property
    def automated_reasoning_policies(self) -> AsyncAutomatedReasoningPolicies:
        return AsyncAutomatedReasoningPolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def blueprints(self) -> AsyncBlueprints:
        return AsyncBlueprints(self._raw_client, self._server, self._auth)

    @cached_property
    def browser_profiles(self) -> AsyncBrowserProfiles:
        return AsyncBrowserProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def browsers(self) -> AsyncBrowsers:
        return AsyncBrowsers(self._raw_client, self._server, self._auth)

    @cached_property
    def build_workflows(self) -> AsyncBuildWorkflows:
        return AsyncBuildWorkflows(self._raw_client, self._server, self._auth)

    @cached_property
    def capacity_providers(self) -> AsyncCapacityProviders:
        return AsyncCapacityProviders(self._raw_client, self._server, self._auth)

    @cached_property
    def code_interpreters(self) -> AsyncCodeInterpreters:
        return AsyncCodeInterpreters(self._raw_client, self._server, self._auth)

    @cached_property
    def configuration_bundles(self) -> AsyncConfigurationBundles:
        return AsyncConfigurationBundles(self._raw_client, self._server, self._auth)

    @cached_property
    def connectors(self) -> AsyncConnectors:
        return AsyncConnectors(self._raw_client, self._server, self._auth)

    @cached_property
    def converse(self) -> AsyncConverse:
        return AsyncConverse(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_models(self) -> AsyncCustomModels:
        return AsyncCustomModels(self._raw_client, self._server, self._auth)

    @cached_property
    def data_automation_libraries(self) -> AsyncDataAutomationLibraries:
        return AsyncDataAutomationLibraries(self._raw_client, self._server, self._auth)

    @cached_property
    def data_automation_projects(self) -> AsyncDataAutomationProjects:
        return AsyncDataAutomationProjects(self._raw_client, self._server, self._auth)

    @cached_property
    def data_sources(self) -> AsyncDataSources:
        return AsyncDataSources(self._raw_client, self._server, self._auth)

    @cached_property
    def datasets(self) -> AsyncDatasets:
        return AsyncDatasets(self._raw_client, self._server, self._auth)

    @cached_property
    def documents(self) -> AsyncDocuments:
        return AsyncDocuments(self._raw_client, self._server, self._auth)

    @cached_property
    def endpoints(self) -> AsyncEndpoints:
        return AsyncEndpoints(self._raw_client, self._server, self._auth)

    @cached_property
    def enforcedguardrailsconfiguration(self) -> AsyncEnforcedguardrailsconfiguration:
        return AsyncEnforcedguardrailsconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def evaluation_jobs(self) -> AsyncEvaluationJobs:
        return AsyncEvaluationJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def evaluations(self) -> AsyncEvaluations:
        return AsyncEvaluations(self._raw_client, self._server, self._auth)

    @cached_property
    def evaluators(self) -> AsyncEvaluators:
        return AsyncEvaluators(self._raw_client, self._server, self._auth)

    @cached_property
    def events(self) -> AsyncEvents:
        return AsyncEvents(self._raw_client, self._server, self._auth)

    @cached_property
    def examples(self) -> AsyncExamples:
        return AsyncExamples(self._raw_client, self._server, self._auth)

    @cached_property
    def executions(self) -> AsyncExecutions:
        return AsyncExecutions(self._raw_client, self._server, self._auth)

    @cached_property
    def flows(self) -> AsyncFlows:
        return AsyncFlows(self._raw_client, self._server, self._auth)

    @cached_property
    def foundation_models(self) -> AsyncFoundationModels:
        return AsyncFoundationModels(self._raw_client, self._server, self._auth)

    @cached_property
    def gateways(self) -> AsyncGateways:
        return AsyncGateways(self._raw_client, self._server, self._auth)

    @cached_property
    def guardrails(self) -> AsyncGuardrails:
        return AsyncGuardrails(self._raw_client, self._server, self._auth)

    @cached_property
    def harnesses(self) -> AsyncHarnesses:
        return AsyncHarnesses(self._raw_client, self._server, self._auth)

    @cached_property
    def identities(self) -> AsyncIdentities:
        return AsyncIdentities(self._raw_client, self._server, self._auth)

    @cached_property
    def imported_models(self) -> AsyncImportedModels:
        return AsyncImportedModels(self._raw_client, self._server, self._auth)

    @cached_property
    def inference(self) -> AsyncInference:
        return AsyncInference(self._raw_client, self._server, self._auth)

    @cached_property
    def inference_profiles(self) -> AsyncInferenceProfiles:
        return AsyncInferenceProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def ingestionjobs(self) -> AsyncIngestionjobs:
        return AsyncIngestionjobs(self._raw_client, self._server, self._auth)

    @cached_property
    def invocations(self) -> AsyncInvocations:
        return AsyncInvocations(self._raw_client, self._server, self._auth)

    @cached_property
    def invocationsteps(self) -> AsyncInvocationsteps:
        return AsyncInvocationsteps(self._raw_client, self._server, self._auth)

    @cached_property
    def knowledge_bases(self) -> AsyncKnowledgeBases:
        return AsyncKnowledgeBases(self._raw_client, self._server, self._auth)

    @cached_property
    def library_ingestion_jobs(self) -> AsyncLibraryIngestionJobs:
        return AsyncLibraryIngestionJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def logging(self) -> AsyncLogging:
        return AsyncLogging(self._raw_client, self._server, self._auth)

    @cached_property
    def marketplace_model(self) -> AsyncMarketplaceModel:
        return AsyncMarketplaceModel(self._raw_client, self._server, self._auth)

    @cached_property
    def memories(self) -> AsyncMemories:
        return AsyncMemories(self._raw_client, self._server, self._auth)

    @cached_property
    def memoryrecords(self) -> AsyncMemoryrecords:
        return AsyncMemoryrecords(self._raw_client, self._server, self._auth)

    @cached_property
    def model_copy_jobs(self) -> AsyncModelCopyJobs:
        return AsyncModelCopyJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def model_customization(self) -> AsyncModelCustomization:
        return AsyncModelCustomization(self._raw_client, self._server, self._auth)

    @cached_property
    def model_import_jobs(self) -> AsyncModelImportJobs:
        return AsyncModelImportJobs(self._raw_client, self._server, self._auth)

    @cached_property
    def online_evaluation_configs(self) -> AsyncOnlineEvaluationConfigs:
        return AsyncOnlineEvaluationConfigs(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def payments(self) -> AsyncPayments:
        return AsyncPayments(self._raw_client, self._server, self._auth)

    @cached_property
    def policies(self) -> AsyncPolicies:
        return AsyncPolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def policy_engines(self) -> AsyncPolicyEngines:
        return AsyncPolicyEngines(self._raw_client, self._server, self._auth)

    @cached_property
    def policy_generations(self) -> AsyncPolicyGenerations:
        return AsyncPolicyGenerations(self._raw_client, self._server, self._auth)

    @cached_property
    def prompt_routers(self) -> AsyncPromptRouters:
        return AsyncPromptRouters(self._raw_client, self._server, self._auth)

    @cached_property
    def prompts(self) -> AsyncPrompts:
        return AsyncPrompts(self._raw_client, self._server, self._auth)

    @cached_property
    def provisioned_model_throughput(self) -> AsyncProvisionedModelThroughput:
        return AsyncProvisionedModelThroughput(self._raw_client, self._server, self._auth)

    @cached_property
    def provisioned_throughput(self) -> AsyncProvisionedThroughput:
        return AsyncProvisionedThroughput(self._raw_client, self._server, self._auth)

    @cached_property
    def rate_limits(self) -> AsyncRateLimits:
        return AsyncRateLimits(self._raw_client, self._server, self._auth)

    @cached_property
    def recommendations(self) -> AsyncRecommendations:
        return AsyncRecommendations(self._raw_client, self._server, self._auth)

    @cached_property
    def records(self) -> AsyncRecords:
        return AsyncRecords(self._raw_client, self._server, self._auth)

    @cached_property
    def registries(self) -> AsyncRegistries:
        return AsyncRegistries(self._raw_client, self._server, self._auth)

    @cached_property
    def resource_policy(self) -> AsyncResourcePolicy:
        return AsyncResourcePolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def retrievalinstructions(self) -> AsyncRetrievalinstructions:
        return AsyncRetrievalinstructions(self._raw_client, self._server, self._auth)

    @cached_property
    def rules(self) -> AsyncRules:
        return AsyncRules(self._raw_client, self._server, self._auth)

    @cached_property
    def runtime_endpoints(self) -> AsyncRuntimeEndpoints:
        return AsyncRuntimeEndpoints(self._raw_client, self._server, self._auth)

    @cached_property
    def runtimes(self) -> AsyncRuntimes:
        return AsyncRuntimes(self._raw_client, self._server, self._auth)

    @cached_property
    def sessions(self) -> AsyncSessions:
        return AsyncSessions(self._raw_client, self._server, self._auth)

    @cached_property
    def stop(self) -> AsyncStop:
        return AsyncStop(self._raw_client, self._server, self._auth)

    @cached_property
    def targets(self) -> AsyncTargets:
        return AsyncTargets(self._raw_client, self._server, self._auth)

    @cached_property
    def test_cases(self) -> AsyncTestCases:
        return AsyncTestCases(self._raw_client, self._server, self._auth)

    @cached_property
    def versions(self) -> AsyncVersions:
        return AsyncVersions(self._raw_client, self._server, self._auth)

    @cached_property
    def vpcconfigurations(self) -> AsyncVpcconfigurations:
        return AsyncVpcconfigurations(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonBedrockClient
