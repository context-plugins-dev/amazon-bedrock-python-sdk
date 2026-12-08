from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_automated_reasoning_policy_build_workflow_error import (
    DeleteAutomatedReasoningPolicyBuildWorkflowErrorBody,
    delete_automated_reasoning_policy_build_workflow_error_mapper,
)
from ..errors.get_automated_reasoning_policy_build_workflow_error import (
    GetAutomatedReasoningPolicyBuildWorkflowErrorBody,
    get_automated_reasoning_policy_build_workflow_error_mapper,
)
from ..errors.list_automated_reasoning_policy_build_workflows_error import (
    ListAutomatedReasoningPolicyBuildWorkflowsErrorBody,
    list_automated_reasoning_policy_build_workflows_error_mapper,
)
from ..models.get_automated_reasoning_policy_build_workflow_response import (
    GetAutomatedReasoningPolicyBuildWorkflowResponse,
)
from ..models.list_automated_reasoning_policy_build_workflows_response import (
    ListAutomatedReasoningPolicyBuildWorkflowsResponse,
)
from ..server.server import Server


class BuildWorkflows:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BuildWorkflowsWithRawResponse(client, server, auth)

    def delete_automated_reasoning_policy_build_workflow(
        self,
        policy_arn: str,
        build_workflow_id: str,
        updated_at: RFC3339DateTime,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an Automated Reasoning policy build workflow and its associated artifacts. This permanently removes
        the workflow history and any generated assets.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow you want
                to delete.
            build_workflow_id: The unique identifier of the build workflow to delete.
            updated_at: The timestamp when the build workflow was last updated. This is used for optimistic concurrency
                control to prevent accidental deletion of workflows that have been modified.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ResourceInUseException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_automated_reasoning_policy_build_workflow(
                policy_arn, build_workflow_id, updated_at, request_options=request_options
            ),
        )

    def get_automated_reasoning_policy_build_workflow(
        self, policy_arn: str, build_workflow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAutomatedReasoningPolicyBuildWorkflowResponse:
        """Retrieves detailed information about an Automated Reasoning policy build workflow, including its status,
        configuration, and metadata.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow you want
                to retrieve.
            build_workflow_id: The unique identifier of the build workflow to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_automated_reasoning_policy_build_workflow(
                policy_arn, build_workflow_id, request_options=request_options
            ),
        )

    def list_automated_reasoning_policy_build_workflows(
        self,
        policy_arn: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAutomatedReasoningPolicyBuildWorkflowsResponse:
        """Lists all build workflows for an Automated Reasoning policy, showing the history of policy creation and
        modification attempts.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflows you want
                to list.
            next_token: A pagination token from a previous request to continue listing build workflows from where the
                previous request left off.
            max_results: The maximum number of build workflows to return in a single response. Valid range is 1-100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_automated_reasoning_policy_build_workflows(
                policy_arn, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> BuildWorkflowsWithRawResponse:
        return self._with_raw_response


class AsyncBuildWorkflows:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBuildWorkflowsWithRawResponse(client, server, auth)

    async def delete_automated_reasoning_policy_build_workflow(
        self,
        policy_arn: str,
        build_workflow_id: str,
        updated_at: RFC3339DateTime,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an Automated Reasoning policy build workflow and its associated artifacts. This permanently removes
        the workflow history and any generated assets.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow you want
                to delete.
            build_workflow_id: The unique identifier of the build workflow to delete.
            updated_at: The timestamp when the build workflow was last updated. This is used for optimistic concurrency
                control to prevent accidental deletion of workflows that have been modified.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ResourceInUseException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_automated_reasoning_policy_build_workflow(
                policy_arn, build_workflow_id, updated_at, request_options=request_options
            ),
        )

    async def get_automated_reasoning_policy_build_workflow(
        self, policy_arn: str, build_workflow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAutomatedReasoningPolicyBuildWorkflowResponse:
        """Retrieves detailed information about an Automated Reasoning policy build workflow, including its status,
        configuration, and metadata.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow you want
                to retrieve.
            build_workflow_id: The unique identifier of the build workflow to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_automated_reasoning_policy_build_workflow(
                policy_arn, build_workflow_id, request_options=request_options
            ),
        )

    async def list_automated_reasoning_policy_build_workflows(
        self,
        policy_arn: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAutomatedReasoningPolicyBuildWorkflowsResponse:
        """Lists all build workflows for an Automated Reasoning policy, showing the history of policy creation and
        modification attempts.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflows you want
                to list.
            next_token: A pagination token from a previous request to continue listing build workflows from where the
                previous request left off.
            max_results: The maximum number of build workflows to return in a single response. Valid range is 1-100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_automated_reasoning_policy_build_workflows(
                policy_arn, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncBuildWorkflowsWithRawResponse:
        return self._with_raw_response


class BuildWorkflowsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_automated_reasoning_policy_build_workflow(
        self,
        policy_arn: str,
        build_workflow_id: str,
        updated_at: RFC3339DateTime,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteAutomatedReasoningPolicyBuildWorkflowErrorBody]:
        """Deletes an Automated Reasoning policy build workflow and its associated artifacts. This permanently removes
        the workflow history and any generated assets.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow you want
                to delete.
            build_workflow_id: The unique identifier of the build workflow to delete.
            updated_at: The timestamp when the build workflow was last updated. This is used for optimistic concurrency
                control to prevent accidental deletion of workflows that have been modified.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            query_params=[param[RFC3339DateTime]("updatedAt", updated_at)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_automated_reasoning_policy_build_workflow_error_mapper,
            request_options=request_options,
        )

    def get_automated_reasoning_policy_build_workflow(
        self, policy_arn: str, build_workflow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAutomatedReasoningPolicyBuildWorkflowResponse, GetAutomatedReasoningPolicyBuildWorkflowErrorBody]:
        """Retrieves detailed information about an Automated Reasoning policy build workflow, including its status,
        configuration, and metadata.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow you want
                to retrieve.
            build_workflow_id: The unique identifier of the build workflow to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAutomatedReasoningPolicyBuildWorkflowResponse],
            error_mapper=get_automated_reasoning_policy_build_workflow_error_mapper,
            request_options=request_options,
        )

    def list_automated_reasoning_policy_build_workflows(
        self,
        policy_arn: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListAutomatedReasoningPolicyBuildWorkflowsResponse, ListAutomatedReasoningPolicyBuildWorkflowsErrorBody
    ]:
        """Lists all build workflows for an Automated Reasoning policy, showing the history of policy creation and
        modification attempts.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflows you want
                to list.
            next_token: A pagination token from a previous request to continue listing build workflows from where the
                previous request left off.
            max_results: The maximum number of build workflows to return in a single response. Valid range is 1-100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAutomatedReasoningPolicyBuildWorkflowsResponse],
            error_mapper=list_automated_reasoning_policy_build_workflows_error_mapper,
            request_options=request_options,
        )


class AsyncBuildWorkflowsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_automated_reasoning_policy_build_workflow(
        self,
        policy_arn: str,
        build_workflow_id: str,
        updated_at: RFC3339DateTime,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteAutomatedReasoningPolicyBuildWorkflowErrorBody]:
        """Deletes an Automated Reasoning policy build workflow and its associated artifacts. This permanently removes
        the workflow history and any generated assets.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow you want
                to delete.
            build_workflow_id: The unique identifier of the build workflow to delete.
            updated_at: The timestamp when the build workflow was last updated. This is used for optimistic concurrency
                control to prevent accidental deletion of workflows that have been modified.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            query_params=[param[RFC3339DateTime]("updatedAt", updated_at)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_automated_reasoning_policy_build_workflow_error_mapper,
            request_options=request_options,
        )

    async def get_automated_reasoning_policy_build_workflow(
        self, policy_arn: str, build_workflow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAutomatedReasoningPolicyBuildWorkflowResponse, GetAutomatedReasoningPolicyBuildWorkflowErrorBody]:
        """Retrieves detailed information about an Automated Reasoning policy build workflow, including its status,
        configuration, and metadata.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow you want
                to retrieve.
            build_workflow_id: The unique identifier of the build workflow to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAutomatedReasoningPolicyBuildWorkflowResponse],
            error_mapper=get_automated_reasoning_policy_build_workflow_error_mapper,
            request_options=request_options,
        )

    async def list_automated_reasoning_policy_build_workflows(
        self,
        policy_arn: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListAutomatedReasoningPolicyBuildWorkflowsResponse, ListAutomatedReasoningPolicyBuildWorkflowsErrorBody
    ]:
        """Lists all build workflows for an Automated Reasoning policy, showing the history of policy creation and
        modification attempts.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflows you want
                to list.
            next_token: A pagination token from a previous request to continue listing build workflows from where the
                previous request left off.
            max_results: The maximum number of build workflows to return in a single response. Valid range is 1-100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAutomatedReasoningPolicyBuildWorkflowsResponse],
            error_mapper=list_automated_reasoning_policy_build_workflows_error_mapper,
            request_options=request_options,
        )
