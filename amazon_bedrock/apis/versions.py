from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_automated_reasoning_policy_version2_error import (
    CreateAutomatedReasoningPolicyVersion2ErrorBody,
    create_automated_reasoning_policy_version2_error_mapper,
)
from ..errors.create_blueprint_version_error import (
    CreateBlueprintVersionErrorBody,
    create_blueprint_version_error_mapper,
)
from ..errors.create_dataset_version_error import CreateDatasetVersionErrorBody, create_dataset_version_error_mapper
from ..errors.create_flow_version_error import CreateFlowVersionErrorBody, create_flow_version_error_mapper
from ..errors.create_prompt_version_error import CreatePromptVersionErrorBody, create_prompt_version_error_mapper
from ..errors.create_retrieval_instruction_version_error import (
    CreateRetrievalInstructionVersionErrorBody,
    create_retrieval_instruction_version_error_mapper,
)
from ..errors.delete_flow_version_error import DeleteFlowVersionErrorBody, delete_flow_version_error_mapper
from ..errors.get_configuration_bundle_version_error import (
    GetConfigurationBundleVersionErrorBody,
    get_configuration_bundle_version_error_mapper,
)
from ..errors.get_flow_version_error import GetFlowVersionErrorBody, get_flow_version_error_mapper
from ..errors.list_agent_runtime_versions_error import (
    ListAgentRuntimeVersionsErrorBody,
    list_agent_runtime_versions_error_mapper,
)
from ..errors.list_configuration_bundle_versions_error import (
    ListConfigurationBundleVersionsErrorBody,
    list_configuration_bundle_versions_error_mapper,
)
from ..errors.list_dataset_versions_error import ListDatasetVersionsErrorBody, list_dataset_versions_error_mapper
from ..errors.list_flow_versions_error import ListFlowVersionsErrorBody, list_flow_versions_error_mapper
from ..errors.list_harness_versions_error import ListHarnessVersionsErrorBody, list_harness_versions_error_mapper
from ..errors.list_retrieval_instruction_versions_error import (
    ListRetrievalInstructionVersionsErrorBody,
    list_retrieval_instruction_versions_error_mapper,
)
from ..models.automated_reasoning_policies_versions_request import (
    AutomatedReasoningPoliciesVersionsRequest,
    AutomatedReasoningPoliciesVersionsRequestDict,
)
from ..models.blueprints_versions_request import BlueprintsVersionsRequest, BlueprintsVersionsRequestDict
from ..models.configuration_bundles_versions_request import (
    ConfigurationBundlesVersionsRequest,
    ConfigurationBundlesVersionsRequestDict,
)
from ..models.create_automated_reasoning_policy_version_response import CreateAutomatedReasoningPolicyVersionResponse
from ..models.create_blueprint_version_response import CreateBlueprintVersionResponse
from ..models.create_dataset_version_response import CreateDatasetVersionResponse
from ..models.create_flow_version_response import CreateFlowVersionResponse
from ..models.create_prompt_version_response import CreatePromptVersionResponse
from ..models.create_retrieval_instruction_version_response import CreateRetrievalInstructionVersionResponse
from ..models.datasets_versions_request import DatasetsVersionsRequest, DatasetsVersionsRequestDict
from ..models.delete_flow_version_response import DeleteFlowVersionResponse
from ..models.enums.included_data import IncludedDataOrStr
from ..models.flows_versions_request import FlowsVersionsRequest, FlowsVersionsRequestDict
from ..models.get_configuration_bundle_version_response import GetConfigurationBundleVersionResponse
from ..models.get_flow_version_response import GetFlowVersionResponse
from ..models.list_agent_runtime_versions_response import ListAgentRuntimeVersionsResponse
from ..models.list_configuration_bundle_versions_response import ListConfigurationBundleVersionsResponse
from ..models.list_dataset_versions_response import ListDatasetVersionsResponse
from ..models.list_flow_versions_response import ListFlowVersionsResponse
from ..models.list_harness_versions_response import ListHarnessVersionsResponse
from ..models.list_retrieval_instruction_versions_response import ListRetrievalInstructionVersionsResponse
from ..models.prompts_versions_request import PromptsVersionsRequest, PromptsVersionsRequestDict
from ..models.retrievalinstructions_versions_request import (
    RetrievalinstructionsVersionsRequest,
    RetrievalinstructionsVersionsRequestDict,
)
from ..server.server import Server


class Versions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VersionsWithRawResponse(client, server, auth)

    def create_automated_reasoning_policy_version2(
        self,
        policy_arn: str,
        *,
        body: AutomatedReasoningPoliciesVersionsRequest | AutomatedReasoningPoliciesVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAutomatedReasoningPolicyVersionResponse:
        """Creates a new version of an existing Automated Reasoning policy. This allows you to iterate on your policy
        rules while maintaining previous versions for rollback or comparison purposes.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to create a version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; TooManyTagsException;
                ValidationException InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``ConflictException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_automated_reasoning_policy_version2(
                policy_arn, body=body, request_options=request_options
            ),
        )

    def create_blueprint_version(
        self,
        blueprint_arn: str,
        *,
        body: BlueprintsVersionsRequest | BlueprintsVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateBlueprintVersionResponse:
        """Creates a new version of an existing Amazon Bedrock Data Automation Blueprint

        Args:
            blueprint_arn: ARN generated at the server side when a Blueprint is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockDataAutomationValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_blueprint_version(blueprint_arn, body=body, request_options=request_options)
        )

    def create_dataset_version(
        self,
        dataset_id: str,
        *,
        body: DatasetsVersionsRequest | DatasetsVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDatasetVersionResponse:
        """Publishes the current DRAFT as a new numbered version. The DRAFT is preserved and remains editable after
        publishing. Returns immediately with status UPDATING. Poll GetDataset until status transitions to ACTIVE or
        UPDATE_FAILED.

        Args:
            dataset_id: The unique identifier of the dataset to publish a version for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_dataset_version(dataset_id, body=body, request_options=request_options)
        )

    def create_flow_version(
        self,
        flow_identifier: str,
        *,
        body: FlowsVersionsRequest | FlowsVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFlowVersionResponse:
        """Creates a version of the flow that you can deploy. For more information, see Deploy a flow in Amazon Bedrock
        in the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow that you want to create a version of.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_flow_version(flow_identifier, body=body, request_options=request_options)
        )

    def create_prompt_version(
        self,
        prompt_identifier: str,
        *,
        body: PromptsVersionsRequest | PromptsVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePromptVersionResponse:
        """Creates a static snapshot of your prompt that can be deployed to production. For more information, see Deploy
        prompts using Prompt management by creating versions in the Amazon Bedrock User Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt that you want to create a version of.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_prompt_version(prompt_identifier, body=body, request_options=request_options)
        )

    def create_retrieval_instruction_version(
        self,
        retrieval_instruction_id: str,
        *,
        body: RetrievalinstructionsVersionsRequest | RetrievalinstructionsVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRetrievalInstructionVersionResponse:
        """Creates an immutable numbered version from the retrieval instruction's current reviewed content. The service
        creates the version synchronously. The service numbers versions from 1 and assigns them in order, never reusing
        a number.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction to version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_retrieval_instruction_version(
                retrieval_instruction_id, body=body, request_options=request_options
            ),
        )

    def delete_flow_version(
        self,
        flow_identifier: str,
        flow_version: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteFlowVersionResponse:
        """Deletes a version of a flow.

        Args:
            flow_identifier: The unique identifier of the flow whose version that you want to delete
            flow_version: The version of the flow that you want to delete.
            skip_resource_in_use_check: By default, this value is false and deletion is stopped if the resource is in
                use. If you set it to true, the resource will be deleted even if the resource is in use.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_flow_version(
                flow_identifier,
                flow_version,
                skip_resource_in_use_check=skip_resource_in_use_check,
                request_options=request_options,
            ),
        )

    def get_configuration_bundle_version(
        self, bundle_id: str, version_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetConfigurationBundleVersionResponse:
        """Gets a specific version of a configuration bundle by its version identifier.

        Args:
            bundle_id: The unique identifier of the configuration bundle.
            version_id: The version identifier of the configuration bundle version to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_configuration_bundle_version(
                bundle_id, version_id, request_options=request_options
            ),
        )

    def get_flow_version(
        self,
        flow_identifier: str,
        flow_version: str,
        *,
        included_data: IncludedDataOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFlowVersionResponse:
        """Retrieves information about a version of a flow. For more information, see Deploy a flow in Amazon Bedrock in
        the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow for which to get information.
            flow_version: The version of the flow for which to get information.
            included_data: Controls the scope of data returned. Set to METADATA_ONLY to return only resource metadata.
                Set to ALL_DATA or omit this field to return the full response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_flow_version(
                flow_identifier, flow_version, included_data=included_data, request_options=request_options
            ),
        )

    def list_agent_runtime_versions(
        self,
        agent_runtime_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAgentRuntimeVersionsResponse:
        """Lists all versions of a specific Amazon Secure Agent.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to list versions for.
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_agent_runtime_versions(
                agent_runtime_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_configuration_bundle_versions(
        self,
        bundle_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: ConfigurationBundlesVersionsRequest | ConfigurationBundlesVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConfigurationBundleVersionsResponse:
        """Lists all versions of a configuration bundle, with optional filtering by branch name or creation source.

        Args:
            bundle_id: The unique identifier of the configuration bundle to list versions for.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_configuration_bundle_versions(
                bundle_id, next_token=next_token, max_results=max_results, body=body, request_options=request_options
            ),
        )

    def list_dataset_versions(
        self,
        dataset_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDatasetVersionsResponse:
        """Lists all published versions of a dataset, sorted by version number descending (newest first). Does not
        include the DRAFT working copy.

        Args:
            dataset_id: The unique identifier of the dataset.
            next_token: The token for the next page of results.
            max_results: The maximum number of versions to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_dataset_versions(
                dataset_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_flow_versions(
        self,
        flow_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFlowVersionsResponse:
        """Returns a list of information about each flow. For more information, see Deploy a flow in Amazon Bedrock in
        the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_flow_versions(
                flow_identifier, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_harness_versions(
        self,
        harness_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListHarnessVersionsResponse:
        """Operation to list the versions of a Harness.

        Args:
            harness_id: The ID of the harness whose versions are listed.
            max_results: The maximum number of results to return in a single call.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_harness_versions(
                harness_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_retrieval_instruction_versions(
        self,
        retrieval_instruction_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRetrievalInstructionVersionsResponse:
        """Lists the numbered versions of a retrieval instruction, newest first. DRAFT is not listed; read it with
        GetRetrievalInstruction without retrievalInstructionVersion. Results are paginated. Use the nextToken parameter
        to retrieve additional results.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction whose versions to list.
            max_results: Specifies the maximum number of versions to return in a single page. The service enforces the
                effective upper bound.
            next_token: The pagination token from a previous ListRetrievalInstructionVersions response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_retrieval_instruction_versions(
                retrieval_instruction_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> VersionsWithRawResponse:
        return self._with_raw_response


class AsyncVersions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVersionsWithRawResponse(client, server, auth)

    async def create_automated_reasoning_policy_version2(
        self,
        policy_arn: str,
        *,
        body: AutomatedReasoningPoliciesVersionsRequest | AutomatedReasoningPoliciesVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAutomatedReasoningPolicyVersionResponse:
        """Creates a new version of an existing Automated Reasoning policy. This allows you to iterate on your policy
        rules while maintaining previous versions for rollback or comparison purposes.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to create a version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; TooManyTagsException;
                ValidationException InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``ConflictException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_automated_reasoning_policy_version2(
                policy_arn, body=body, request_options=request_options
            ),
        )

    async def create_blueprint_version(
        self,
        blueprint_arn: str,
        *,
        body: BlueprintsVersionsRequest | BlueprintsVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateBlueprintVersionResponse:
        """Creates a new version of an existing Amazon Bedrock Data Automation Blueprint

        Args:
            blueprint_arn: ARN generated at the server side when a Blueprint is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockDataAutomationValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_blueprint_version(
                blueprint_arn, body=body, request_options=request_options
            ),
        )

    async def create_dataset_version(
        self,
        dataset_id: str,
        *,
        body: DatasetsVersionsRequest | DatasetsVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDatasetVersionResponse:
        """Publishes the current DRAFT as a new numbered version. The DRAFT is preserved and remains editable after
        publishing. Returns immediately with status UPDATING. Poll GetDataset until status transitions to ACTIVE or
        UPDATE_FAILED.

        Args:
            dataset_id: The unique identifier of the dataset to publish a version for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_dataset_version(dataset_id, body=body, request_options=request_options)
        )

    async def create_flow_version(
        self,
        flow_identifier: str,
        *,
        body: FlowsVersionsRequest | FlowsVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFlowVersionResponse:
        """Creates a version of the flow that you can deploy. For more information, see Deploy a flow in Amazon Bedrock
        in the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow that you want to create a version of.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_flow_version(
                flow_identifier, body=body, request_options=request_options
            ),
        )

    async def create_prompt_version(
        self,
        prompt_identifier: str,
        *,
        body: PromptsVersionsRequest | PromptsVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePromptVersionResponse:
        """Creates a static snapshot of your prompt that can be deployed to production. For more information, see Deploy
        prompts using Prompt management by creating versions in the Amazon Bedrock User Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt that you want to create a version of.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_prompt_version(
                prompt_identifier, body=body, request_options=request_options
            ),
        )

    async def create_retrieval_instruction_version(
        self,
        retrieval_instruction_id: str,
        *,
        body: RetrievalinstructionsVersionsRequest | RetrievalinstructionsVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRetrievalInstructionVersionResponse:
        """Creates an immutable numbered version from the retrieval instruction's current reviewed content. The service
        creates the version synchronously. The service numbers versions from 1 and assigns them in order, never reusing
        a number.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction to version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_retrieval_instruction_version(
                retrieval_instruction_id, body=body, request_options=request_options
            ),
        )

    async def delete_flow_version(
        self,
        flow_identifier: str,
        flow_version: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteFlowVersionResponse:
        """Deletes a version of a flow.

        Args:
            flow_identifier: The unique identifier of the flow whose version that you want to delete
            flow_version: The version of the flow that you want to delete.
            skip_resource_in_use_check: By default, this value is false and deletion is stopped if the resource is in
                use. If you set it to true, the resource will be deleted even if the resource is in use.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_flow_version(
                flow_identifier,
                flow_version,
                skip_resource_in_use_check=skip_resource_in_use_check,
                request_options=request_options,
            ),
        )

    async def get_configuration_bundle_version(
        self, bundle_id: str, version_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetConfigurationBundleVersionResponse:
        """Gets a specific version of a configuration bundle by its version identifier.

        Args:
            bundle_id: The unique identifier of the configuration bundle.
            version_id: The version identifier of the configuration bundle version to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_configuration_bundle_version(
                bundle_id, version_id, request_options=request_options
            ),
        )

    async def get_flow_version(
        self,
        flow_identifier: str,
        flow_version: str,
        *,
        included_data: IncludedDataOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFlowVersionResponse:
        """Retrieves information about a version of a flow. For more information, see Deploy a flow in Amazon Bedrock in
        the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow for which to get information.
            flow_version: The version of the flow for which to get information.
            included_data: Controls the scope of data returned. Set to METADATA_ONLY to return only resource metadata.
                Set to ALL_DATA or omit this field to return the full response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_flow_version(
                flow_identifier, flow_version, included_data=included_data, request_options=request_options
            ),
        )

    async def list_agent_runtime_versions(
        self,
        agent_runtime_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAgentRuntimeVersionsResponse:
        """Lists all versions of a specific Amazon Secure Agent.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to list versions for.
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_agent_runtime_versions(
                agent_runtime_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_configuration_bundle_versions(
        self,
        bundle_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: ConfigurationBundlesVersionsRequest | ConfigurationBundlesVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConfigurationBundleVersionsResponse:
        """Lists all versions of a configuration bundle, with optional filtering by branch name or creation source.

        Args:
            bundle_id: The unique identifier of the configuration bundle to list versions for.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_configuration_bundle_versions(
                bundle_id, next_token=next_token, max_results=max_results, body=body, request_options=request_options
            ),
        )

    async def list_dataset_versions(
        self,
        dataset_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDatasetVersionsResponse:
        """Lists all published versions of a dataset, sorted by version number descending (newest first). Does not
        include the DRAFT working copy.

        Args:
            dataset_id: The unique identifier of the dataset.
            next_token: The token for the next page of results.
            max_results: The maximum number of versions to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_dataset_versions(
                dataset_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_flow_versions(
        self,
        flow_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFlowVersionsResponse:
        """Returns a list of information about each flow. For more information, see Deploy a flow in Amazon Bedrock in
        the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_flow_versions(
                flow_identifier, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_harness_versions(
        self,
        harness_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListHarnessVersionsResponse:
        """Operation to list the versions of a Harness.

        Args:
            harness_id: The ID of the harness whose versions are listed.
            max_results: The maximum number of results to return in a single call.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_harness_versions(
                harness_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_retrieval_instruction_versions(
        self,
        retrieval_instruction_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRetrievalInstructionVersionsResponse:
        """Lists the numbered versions of a retrieval instruction, newest first. DRAFT is not listed; read it with
        GetRetrievalInstruction without retrievalInstructionVersion. Results are paginated. Use the nextToken parameter
        to retrieve additional results.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction whose versions to list.
            max_results: Specifies the maximum number of versions to return in a single page. The service enforces the
                effective upper bound.
            next_token: The pagination token from a previous ListRetrievalInstructionVersions response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_retrieval_instruction_versions(
                retrieval_instruction_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncVersionsWithRawResponse:
        return self._with_raw_response


class VersionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_automated_reasoning_policy_version2(
        self,
        policy_arn: str,
        *,
        body: AutomatedReasoningPoliciesVersionsRequest | AutomatedReasoningPoliciesVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAutomatedReasoningPolicyVersionResponse, CreateAutomatedReasoningPolicyVersion2ErrorBody]:
        """Creates a new version of an existing Automated Reasoning policy. This allows you to iterate on your policy
        rules while maintaining previous versions for rollback or comparison purposes.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to create a version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/versions"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AutomatedReasoningPoliciesVersionsRequest | AutomatedReasoningPoliciesVersionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAutomatedReasoningPolicyVersionResponse],
            error_mapper=create_automated_reasoning_policy_version2_error_mapper,
            request_options=request_options,
        )

    def create_blueprint_version(
        self,
        blueprint_arn: str,
        *,
        body: BlueprintsVersionsRequest | BlueprintsVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBlueprintVersionResponse, CreateBlueprintVersionErrorBody]:
        """Creates a new version of an existing Amazon Bedrock Data Automation Blueprint

        Args:
            blueprint_arn: ARN generated at the server side when a Blueprint is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/blueprints/{blueprintArn}/versions/"),
            path_params=[param[str]("blueprintArn", blueprint_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BlueprintsVersionsRequest | BlueprintsVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateBlueprintVersionResponse],
            error_mapper=create_blueprint_version_error_mapper,
            request_options=request_options,
        )

    def create_dataset_version(
        self,
        dataset_id: str,
        *,
        body: DatasetsVersionsRequest | DatasetsVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDatasetVersionResponse, CreateDatasetVersionErrorBody]:
        """Publishes the current DRAFT as a new numbered version. The DRAFT is preserved and remains editable after
        publishing. Returns immediately with status UPDATING. Poll GetDataset until status transitions to ACTIVE or
        UPDATE_FAILED.

        Args:
            dataset_id: The unique identifier of the dataset to publish a version for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets/{datasetId}/versions"),
            path_params=[param[str]("datasetId", dataset_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasetsVersionsRequest | DatasetsVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDatasetVersionResponse],
            error_mapper=create_dataset_version_error_mapper,
            request_options=request_options,
        )

    def create_flow_version(
        self,
        flow_identifier: str,
        *,
        body: FlowsVersionsRequest | FlowsVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFlowVersionResponse, CreateFlowVersionErrorBody]:
        """Creates a version of the flow that you can deploy. For more information, see Deploy a flow in Amazon Bedrock
        in the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow that you want to create a version of.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/{flowIdentifier}/versions"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FlowsVersionsRequest | FlowsVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFlowVersionResponse],
            error_mapper=create_flow_version_error_mapper,
            request_options=request_options,
        )

    def create_prompt_version(
        self,
        prompt_identifier: str,
        *,
        body: PromptsVersionsRequest | PromptsVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePromptVersionResponse, CreatePromptVersionErrorBody]:
        """Creates a static snapshot of your prompt that can be deployed to production. For more information, see Deploy
        prompts using Prompt management by creating versions in the Amazon Bedrock User Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt that you want to create a version of.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/prompts/{promptIdentifier}/versions"),
            path_params=[param[str]("promptIdentifier", prompt_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PromptsVersionsRequest | PromptsVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePromptVersionResponse],
            error_mapper=create_prompt_version_error_mapper,
            request_options=request_options,
        )

    def create_retrieval_instruction_version(
        self,
        retrieval_instruction_id: str,
        *,
        body: RetrievalinstructionsVersionsRequest | RetrievalinstructionsVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRetrievalInstructionVersionResponse, CreateRetrievalInstructionVersionErrorBody]:
        """Creates an immutable numbered version from the retrieval instruction's current reviewed content. The service
        creates the version synchronously. The service numbers versions from 1 and assigns them in order, never reusing
        a number.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction to version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/retrievalinstructions/{retrievalInstructionId}/versions"
            ),
            path_params=[param[str]("retrievalInstructionId", retrieval_instruction_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RetrievalinstructionsVersionsRequest | RetrievalinstructionsVersionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRetrievalInstructionVersionResponse],
            error_mapper=create_retrieval_instruction_version_error_mapper,
            request_options=request_options,
        )

    def delete_flow_version(
        self,
        flow_identifier: str,
        flow_version: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteFlowVersionResponse, DeleteFlowVersionErrorBody]:
        """Deletes a version of a flow.

        Args:
            flow_identifier: The unique identifier of the flow whose version that you want to delete
            flow_version: The version of the flow that you want to delete.
            skip_resource_in_use_check: By default, this value is false and deletion is stopped if the resource is in
                use. If you set it to true, the resource will be deleted even if the resource is in use.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/flows/{flowIdentifier}/versions/{flowVersion}/"
            ),
            path_params=[param[str]("flowIdentifier", flow_identifier), param[str]("flowVersion", flow_version)],
            query_params=[param[bool | None]("skipResourceInUseCheck", skip_resource_in_use_check)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteFlowVersionResponse],
            error_mapper=delete_flow_version_error_mapper,
            request_options=request_options,
        )

    def get_configuration_bundle_version(
        self, bundle_id: str, version_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetConfigurationBundleVersionResponse, GetConfigurationBundleVersionErrorBody]:
        """Gets a specific version of a configuration bundle by its version identifier.

        Args:
            bundle_id: The unique identifier of the configuration bundle.
            version_id: The version identifier of the configuration bundle version to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/configuration-bundles/{bundleId}/versions/{versionId}"
            ),
            path_params=[param[str]("bundleId", bundle_id), param[str]("versionId", version_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConfigurationBundleVersionResponse],
            error_mapper=get_configuration_bundle_version_error_mapper,
            request_options=request_options,
        )

    def get_flow_version(
        self,
        flow_identifier: str,
        flow_version: str,
        *,
        included_data: IncludedDataOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFlowVersionResponse, GetFlowVersionErrorBody]:
        """Retrieves information about a version of a flow. For more information, see Deploy a flow in Amazon Bedrock in
        the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow for which to get information.
            flow_version: The version of the flow for which to get information.
            included_data: Controls the scope of data returned. Set to METADATA_ONLY to return only resource metadata.
                Set to ALL_DATA or omit this field to return the full response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/flows/{flowIdentifier}/versions/{flowVersion}/"
            ),
            path_params=[param[str]("flowIdentifier", flow_identifier), param[str]("flowVersion", flow_version)],
            query_params=[param[IncludedDataOrStr | None]("includedData", included_data)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFlowVersionResponse],
            error_mapper=get_flow_version_error_mapper,
            request_options=request_options,
        )

    def list_agent_runtime_versions(
        self,
        agent_runtime_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentRuntimeVersionsResponse, ListAgentRuntimeVersionsErrorBody]:
        """Lists all versions of a specific Amazon Secure Agent.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to list versions for.
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/runtimes/{agentRuntimeId}/versions/"
            ),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAgentRuntimeVersionsResponse],
            error_mapper=list_agent_runtime_versions_error_mapper,
            request_options=request_options,
        )

    def list_configuration_bundle_versions(
        self,
        bundle_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: ConfigurationBundlesVersionsRequest | ConfigurationBundlesVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConfigurationBundleVersionsResponse, ListConfigurationBundleVersionsErrorBody]:
        """Lists all versions of a configuration bundle, with optional filtering by branch name or creation source.

        Args:
            bundle_id: The unique identifier of the configuration bundle to list versions for.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/configuration-bundles/{bundleId}/versions"
            ),
            path_params=[param[str]("bundleId", bundle_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfigurationBundlesVersionsRequest | ConfigurationBundlesVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConfigurationBundleVersionsResponse],
            error_mapper=list_configuration_bundle_versions_error_mapper,
            request_options=request_options,
        )

    def list_dataset_versions(
        self,
        dataset_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDatasetVersionsResponse, ListDatasetVersionsErrorBody]:
        """Lists all published versions of a dataset, sorted by version number descending (newest first). Does not
        include the DRAFT working copy.

        Args:
            dataset_id: The unique identifier of the dataset.
            next_token: The token for the next page of results.
            max_results: The maximum number of versions to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets/{datasetId}/versions"),
            path_params=[param[str]("datasetId", dataset_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDatasetVersionsResponse],
            error_mapper=list_dataset_versions_error_mapper,
            request_options=request_options,
        )

    def list_flow_versions(
        self,
        flow_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFlowVersionsResponse, ListFlowVersionsErrorBody]:
        """Returns a list of information about each flow. For more information, see Deploy a flow in Amazon Bedrock in
        the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/{flowIdentifier}/versions"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFlowVersionsResponse],
            error_mapper=list_flow_versions_error_mapper,
            request_options=request_options,
        )

    def list_harness_versions(
        self,
        harness_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListHarnessVersionsResponse, ListHarnessVersionsErrorBody]:
        """Operation to list the versions of a Harness.

        Args:
            harness_id: The ID of the harness whose versions are listed.
            max_results: The maximum number of results to return in a single call.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/harnesses/{harnessId}/versions"),
            path_params=[param[str]("harnessId", harness_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListHarnessVersionsResponse],
            error_mapper=list_harness_versions_error_mapper,
            request_options=request_options,
        )

    def list_retrieval_instruction_versions(
        self,
        retrieval_instruction_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRetrievalInstructionVersionsResponse, ListRetrievalInstructionVersionsErrorBody]:
        """Lists the numbered versions of a retrieval instruction, newest first. DRAFT is not listed; read it with
        GetRetrievalInstruction without retrievalInstructionVersion. Results are paginated. Use the nextToken parameter
        to retrieve additional results.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction whose versions to list.
            max_results: Specifies the maximum number of versions to return in a single page. The service enforces the
                effective upper bound.
            next_token: The pagination token from a previous ListRetrievalInstructionVersions response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/retrievalinstructions/{retrievalInstructionId}/versions"
            ),
            path_params=[param[str]("retrievalInstructionId", retrieval_instruction_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRetrievalInstructionVersionsResponse],
            error_mapper=list_retrieval_instruction_versions_error_mapper,
            request_options=request_options,
        )


class AsyncVersionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_automated_reasoning_policy_version2(
        self,
        policy_arn: str,
        *,
        body: AutomatedReasoningPoliciesVersionsRequest | AutomatedReasoningPoliciesVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAutomatedReasoningPolicyVersionResponse, CreateAutomatedReasoningPolicyVersion2ErrorBody]:
        """Creates a new version of an existing Automated Reasoning policy. This allows you to iterate on your policy
        rules while maintaining previous versions for rollback or comparison purposes.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to create a version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/versions"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AutomatedReasoningPoliciesVersionsRequest | AutomatedReasoningPoliciesVersionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAutomatedReasoningPolicyVersionResponse],
            error_mapper=create_automated_reasoning_policy_version2_error_mapper,
            request_options=request_options,
        )

    async def create_blueprint_version(
        self,
        blueprint_arn: str,
        *,
        body: BlueprintsVersionsRequest | BlueprintsVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBlueprintVersionResponse, CreateBlueprintVersionErrorBody]:
        """Creates a new version of an existing Amazon Bedrock Data Automation Blueprint

        Args:
            blueprint_arn: ARN generated at the server side when a Blueprint is created
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/blueprints/{blueprintArn}/versions/"),
            path_params=[param[str]("blueprintArn", blueprint_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BlueprintsVersionsRequest | BlueprintsVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateBlueprintVersionResponse],
            error_mapper=create_blueprint_version_error_mapper,
            request_options=request_options,
        )

    async def create_dataset_version(
        self,
        dataset_id: str,
        *,
        body: DatasetsVersionsRequest | DatasetsVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDatasetVersionResponse, CreateDatasetVersionErrorBody]:
        """Publishes the current DRAFT as a new numbered version. The DRAFT is preserved and remains editable after
        publishing. Returns immediately with status UPDATING. Poll GetDataset until status transitions to ACTIVE or
        UPDATE_FAILED.

        Args:
            dataset_id: The unique identifier of the dataset to publish a version for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets/{datasetId}/versions"),
            path_params=[param[str]("datasetId", dataset_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasetsVersionsRequest | DatasetsVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDatasetVersionResponse],
            error_mapper=create_dataset_version_error_mapper,
            request_options=request_options,
        )

    async def create_flow_version(
        self,
        flow_identifier: str,
        *,
        body: FlowsVersionsRequest | FlowsVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFlowVersionResponse, CreateFlowVersionErrorBody]:
        """Creates a version of the flow that you can deploy. For more information, see Deploy a flow in Amazon Bedrock
        in the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow that you want to create a version of.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/{flowIdentifier}/versions"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FlowsVersionsRequest | FlowsVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFlowVersionResponse],
            error_mapper=create_flow_version_error_mapper,
            request_options=request_options,
        )

    async def create_prompt_version(
        self,
        prompt_identifier: str,
        *,
        body: PromptsVersionsRequest | PromptsVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePromptVersionResponse, CreatePromptVersionErrorBody]:
        """Creates a static snapshot of your prompt that can be deployed to production. For more information, see Deploy
        prompts using Prompt management by creating versions in the Amazon Bedrock User Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt that you want to create a version of.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/prompts/{promptIdentifier}/versions"),
            path_params=[param[str]("promptIdentifier", prompt_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PromptsVersionsRequest | PromptsVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePromptVersionResponse],
            error_mapper=create_prompt_version_error_mapper,
            request_options=request_options,
        )

    async def create_retrieval_instruction_version(
        self,
        retrieval_instruction_id: str,
        *,
        body: RetrievalinstructionsVersionsRequest | RetrievalinstructionsVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRetrievalInstructionVersionResponse, CreateRetrievalInstructionVersionErrorBody]:
        """Creates an immutable numbered version from the retrieval instruction's current reviewed content. The service
        creates the version synchronously. The service numbers versions from 1 and assigns them in order, never reusing
        a number.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction to version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/retrievalinstructions/{retrievalInstructionId}/versions"
            ),
            path_params=[param[str]("retrievalInstructionId", retrieval_instruction_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RetrievalinstructionsVersionsRequest | RetrievalinstructionsVersionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRetrievalInstructionVersionResponse],
            error_mapper=create_retrieval_instruction_version_error_mapper,
            request_options=request_options,
        )

    async def delete_flow_version(
        self,
        flow_identifier: str,
        flow_version: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteFlowVersionResponse, DeleteFlowVersionErrorBody]:
        """Deletes a version of a flow.

        Args:
            flow_identifier: The unique identifier of the flow whose version that you want to delete
            flow_version: The version of the flow that you want to delete.
            skip_resource_in_use_check: By default, this value is false and deletion is stopped if the resource is in
                use. If you set it to true, the resource will be deleted even if the resource is in use.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/flows/{flowIdentifier}/versions/{flowVersion}/"
            ),
            path_params=[param[str]("flowIdentifier", flow_identifier), param[str]("flowVersion", flow_version)],
            query_params=[param[bool | None]("skipResourceInUseCheck", skip_resource_in_use_check)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteFlowVersionResponse],
            error_mapper=delete_flow_version_error_mapper,
            request_options=request_options,
        )

    async def get_configuration_bundle_version(
        self, bundle_id: str, version_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetConfigurationBundleVersionResponse, GetConfigurationBundleVersionErrorBody]:
        """Gets a specific version of a configuration bundle by its version identifier.

        Args:
            bundle_id: The unique identifier of the configuration bundle.
            version_id: The version identifier of the configuration bundle version to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/configuration-bundles/{bundleId}/versions/{versionId}"
            ),
            path_params=[param[str]("bundleId", bundle_id), param[str]("versionId", version_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConfigurationBundleVersionResponse],
            error_mapper=get_configuration_bundle_version_error_mapper,
            request_options=request_options,
        )

    async def get_flow_version(
        self,
        flow_identifier: str,
        flow_version: str,
        *,
        included_data: IncludedDataOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFlowVersionResponse, GetFlowVersionErrorBody]:
        """Retrieves information about a version of a flow. For more information, see Deploy a flow in Amazon Bedrock in
        the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow for which to get information.
            flow_version: The version of the flow for which to get information.
            included_data: Controls the scope of data returned. Set to METADATA_ONLY to return only resource metadata.
                Set to ALL_DATA or omit this field to return the full response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/flows/{flowIdentifier}/versions/{flowVersion}/"
            ),
            path_params=[param[str]("flowIdentifier", flow_identifier), param[str]("flowVersion", flow_version)],
            query_params=[param[IncludedDataOrStr | None]("includedData", included_data)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFlowVersionResponse],
            error_mapper=get_flow_version_error_mapper,
            request_options=request_options,
        )

    async def list_agent_runtime_versions(
        self,
        agent_runtime_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentRuntimeVersionsResponse, ListAgentRuntimeVersionsErrorBody]:
        """Lists all versions of a specific Amazon Secure Agent.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to list versions for.
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/runtimes/{agentRuntimeId}/versions/"
            ),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAgentRuntimeVersionsResponse],
            error_mapper=list_agent_runtime_versions_error_mapper,
            request_options=request_options,
        )

    async def list_configuration_bundle_versions(
        self,
        bundle_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: ConfigurationBundlesVersionsRequest | ConfigurationBundlesVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConfigurationBundleVersionsResponse, ListConfigurationBundleVersionsErrorBody]:
        """Lists all versions of a configuration bundle, with optional filtering by branch name or creation source.

        Args:
            bundle_id: The unique identifier of the configuration bundle to list versions for.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/configuration-bundles/{bundleId}/versions"
            ),
            path_params=[param[str]("bundleId", bundle_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfigurationBundlesVersionsRequest | ConfigurationBundlesVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConfigurationBundleVersionsResponse],
            error_mapper=list_configuration_bundle_versions_error_mapper,
            request_options=request_options,
        )

    async def list_dataset_versions(
        self,
        dataset_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDatasetVersionsResponse, ListDatasetVersionsErrorBody]:
        """Lists all published versions of a dataset, sorted by version number descending (newest first). Does not
        include the DRAFT working copy.

        Args:
            dataset_id: The unique identifier of the dataset.
            next_token: The token for the next page of results.
            max_results: The maximum number of versions to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets/{datasetId}/versions"),
            path_params=[param[str]("datasetId", dataset_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDatasetVersionsResponse],
            error_mapper=list_dataset_versions_error_mapper,
            request_options=request_options,
        )

    async def list_flow_versions(
        self,
        flow_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFlowVersionsResponse, ListFlowVersionsErrorBody]:
        """Returns a list of information about each flow. For more information, see Deploy a flow in Amazon Bedrock in
        the Amazon Bedrock User Guide.

        Args:
            flow_identifier: The unique identifier of the flow.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/flows/{flowIdentifier}/versions"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFlowVersionsResponse],
            error_mapper=list_flow_versions_error_mapper,
            request_options=request_options,
        )

    async def list_harness_versions(
        self,
        harness_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListHarnessVersionsResponse, ListHarnessVersionsErrorBody]:
        """Operation to list the versions of a Harness.

        Args:
            harness_id: The ID of the harness whose versions are listed.
            max_results: The maximum number of results to return in a single call.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/harnesses/{harnessId}/versions"),
            path_params=[param[str]("harnessId", harness_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListHarnessVersionsResponse],
            error_mapper=list_harness_versions_error_mapper,
            request_options=request_options,
        )

    async def list_retrieval_instruction_versions(
        self,
        retrieval_instruction_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRetrievalInstructionVersionsResponse, ListRetrievalInstructionVersionsErrorBody]:
        """Lists the numbered versions of a retrieval instruction, newest first. DRAFT is not listed; read it with
        GetRetrievalInstruction without retrievalInstructionVersion. Results are paginated. Use the nextToken parameter
        to retrieve additional results.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction whose versions to list.
            max_results: Specifies the maximum number of versions to return in a single page. The service enforces the
                effective upper bound.
            next_token: The pagination token from a previous ListRetrievalInstructionVersions response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/retrievalinstructions/{retrievalInstructionId}/versions"
            ),
            path_params=[param[str]("retrievalInstructionId", retrieval_instruction_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRetrievalInstructionVersionsResponse],
            error_mapper=list_retrieval_instruction_versions_error_mapper,
            request_options=request_options,
        )
