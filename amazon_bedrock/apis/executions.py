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
from ..errors.get_flow_execution_error import GetFlowExecutionErrorBody, get_flow_execution_error_mapper
from ..errors.list_flow_executions_error import ListFlowExecutionsErrorBody, list_flow_executions_error_mapper
from ..errors.start_flow_execution_error import StartFlowExecutionErrorBody, start_flow_execution_error_mapper
from ..models.flows_aliases_executions_request import FlowsAliasesExecutionsRequest, FlowsAliasesExecutionsRequestDict
from ..models.get_flow_execution_response import GetFlowExecutionResponse
from ..models.list_flow_executions_response import ListFlowExecutionsResponse
from ..models.start_flow_execution_response import StartFlowExecutionResponse
from ..server.server import Server


class Executions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ExecutionsWithRawResponse(client, server, auth)

    def get_flow_execution(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        execution_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFlowExecutionResponse:
        """Retrieves details about a specific flow execution, including its status, start and end times, and any errors
        that occurred during execution.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias used for the execution.
            execution_identifier: The unique identifier of the flow execution to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_flow_execution(
                flow_identifier, flow_alias_identifier, execution_identifier, request_options=request_options
            ),
        )

    def list_flow_executions(
        self,
        flow_identifier: str,
        *,
        flow_alias_identifier: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFlowExecutionsResponse:
        """Lists all executions of a flow. Results can be paginated and include summary information about each
        execution, such as status, start and end times, and the execution's Amazon Resource Name (ARN). Flow executions
        is in preview release for Amazon Bedrock and is subject to change.

        Args:
            flow_identifier: The unique identifier of the flow to list executions for.
            flow_alias_identifier: The unique identifier of the flow alias to list executions for.
            max_results: The maximum number of flow executions to return in a single response. If more executions exist
                than the specified maxResults value, a token is included in the response so that the remaining results
                can be retrieved.
            next_token: A token to retrieve the next set of results. This value is returned in the response if more
                results are available.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_flow_executions(
                flow_identifier,
                flow_alias_identifier=flow_alias_identifier,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def start_flow_execution(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        *,
        body: FlowsAliasesExecutionsRequest | FlowsAliasesExecutionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartFlowExecutionResponse:
        """Starts an execution of an Amazon Bedrock flow. Unlike flows that run until completion or time out after five
        minutes, flow executions let you run flows asynchronously for longer durations. Flow executions also yield
        control so that your application can perform other tasks. This operation returns an Amazon Resource Name (ARN)
        that you can use to track and manage your flow execution. Flow executions is in preview release for Amazon
        Bedrock and is subject to change.

        Args:
            flow_identifier: The unique identifier of the flow to execute.
            flow_alias_identifier: The unique identifier of the flow alias to use for the flow execution.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException; ValidationException
                ThrottlingException ``error`` is ``ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | DependencyFailedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(
            self._with_raw_response.start_flow_execution(
                flow_identifier, flow_alias_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ExecutionsWithRawResponse:
        return self._with_raw_response


class AsyncExecutions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncExecutionsWithRawResponse(client, server, auth)

    async def get_flow_execution(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        execution_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFlowExecutionResponse:
        """Retrieves details about a specific flow execution, including its status, start and end times, and any errors
        that occurred during execution.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias used for the execution.
            execution_identifier: The unique identifier of the flow execution to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_flow_execution(
                flow_identifier, flow_alias_identifier, execution_identifier, request_options=request_options
            ),
        )

    async def list_flow_executions(
        self,
        flow_identifier: str,
        *,
        flow_alias_identifier: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFlowExecutionsResponse:
        """Lists all executions of a flow. Results can be paginated and include summary information about each
        execution, such as status, start and end times, and the execution's Amazon Resource Name (ARN). Flow executions
        is in preview release for Amazon Bedrock and is subject to change.

        Args:
            flow_identifier: The unique identifier of the flow to list executions for.
            flow_alias_identifier: The unique identifier of the flow alias to list executions for.
            max_results: The maximum number of flow executions to return in a single response. If more executions exist
                than the specified maxResults value, a token is included in the response so that the remaining results
                can be retrieved.
            next_token: A token to retrieve the next set of results. This value is returned in the response if more
                results are available.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_flow_executions(
                flow_identifier,
                flow_alias_identifier=flow_alias_identifier,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def start_flow_execution(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        *,
        body: FlowsAliasesExecutionsRequest | FlowsAliasesExecutionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartFlowExecutionResponse:
        """Starts an execution of an Amazon Bedrock flow. Unlike flows that run until completion or time out after five
        minutes, flow executions let you run flows asynchronously for longer durations. Flow executions also yield
        control so that your application can perform other tasks. This operation returns an Amazon Resource Name (ARN)
        that you can use to track and manage your flow execution. Flow executions is in preview release for Amazon
        Bedrock and is subject to change.

        Args:
            flow_identifier: The unique identifier of the flow to execute.
            flow_alias_identifier: The unique identifier of the flow alias to use for the flow execution.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException; ValidationException
                ThrottlingException ``error`` is ``ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | DependencyFailedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_flow_execution(
                flow_identifier, flow_alias_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncExecutionsWithRawResponse:
        return self._with_raw_response


class ExecutionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_flow_execution(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        execution_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFlowExecutionResponse, GetFlowExecutionErrorBody]:
        """Retrieves details about a specific flow execution, including its status, start and end times, and any errors
        that occurred during execution.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias used for the execution.
            execution_identifier: The unique identifier of the flow execution to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary(
                "/flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions/{executionIdentifier}"
            ),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("flowAliasIdentifier", flow_alias_identifier),
                param[str]("executionIdentifier", execution_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFlowExecutionResponse],
            error_mapper=get_flow_execution_error_mapper,
            request_options=request_options,
        )

    def list_flow_executions(
        self,
        flow_identifier: str,
        *,
        flow_alias_identifier: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFlowExecutionsResponse, ListFlowExecutionsErrorBody]:
        """Lists all executions of a flow. Results can be paginated and include summary information about each
        execution, such as status, start and end times, and the execution's Amazon Resource Name (ARN). Flow executions
        is in preview release for Amazon Bedrock and is subject to change.

        Args:
            flow_identifier: The unique identifier of the flow to list executions for.
            flow_alias_identifier: The unique identifier of the flow alias to list executions for.
            max_results: The maximum number of flow executions to return in a single response. If more executions exist
                than the specified maxResults value, a token is included in the response so that the remaining results
                can be retrieved.
            next_token: A token to retrieve the next set of results. This value is returned in the response if more
                results are available.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/flows/{flowIdentifier}/executions"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            query_params=[
                param[str | None]("flowAliasIdentifier", flow_alias_identifier),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFlowExecutionsResponse],
            error_mapper=list_flow_executions_error_mapper,
            request_options=request_options,
        )

    def start_flow_execution(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        *,
        body: FlowsAliasesExecutionsRequest | FlowsAliasesExecutionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartFlowExecutionResponse, StartFlowExecutionErrorBody]:
        """Starts an execution of an Amazon Bedrock flow. Unlike flows that run until completion or time out after five
        minutes, flow executions let you run flows asynchronously for longer durations. Flow executions also yield
        control so that your application can perform other tasks. This operation returns an Amazon Resource Name (ARN)
        that you can use to track and manage your flow execution. Flow executions is in preview release for Amazon
        Bedrock and is subject to change.

        Args:
            flow_identifier: The unique identifier of the flow to execute.
            flow_alias_identifier: The unique identifier of the flow alias to use for the flow execution.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions"),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("flowAliasIdentifier", flow_alias_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FlowsAliasesExecutionsRequest | FlowsAliasesExecutionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartFlowExecutionResponse],
            error_mapper=start_flow_execution_error_mapper,
            request_options=request_options,
        )


class AsyncExecutionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_flow_execution(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        execution_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFlowExecutionResponse, GetFlowExecutionErrorBody]:
        """Retrieves details about a specific flow execution, including its status, start and end times, and any errors
        that occurred during execution.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias used for the execution.
            execution_identifier: The unique identifier of the flow execution to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary(
                "/flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions/{executionIdentifier}"
            ),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("flowAliasIdentifier", flow_alias_identifier),
                param[str]("executionIdentifier", execution_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFlowExecutionResponse],
            error_mapper=get_flow_execution_error_mapper,
            request_options=request_options,
        )

    async def list_flow_executions(
        self,
        flow_identifier: str,
        *,
        flow_alias_identifier: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFlowExecutionsResponse, ListFlowExecutionsErrorBody]:
        """Lists all executions of a flow. Results can be paginated and include summary information about each
        execution, such as status, start and end times, and the execution's Amazon Resource Name (ARN). Flow executions
        is in preview release for Amazon Bedrock and is subject to change.

        Args:
            flow_identifier: The unique identifier of the flow to list executions for.
            flow_alias_identifier: The unique identifier of the flow alias to list executions for.
            max_results: The maximum number of flow executions to return in a single response. If more executions exist
                than the specified maxResults value, a token is included in the response so that the remaining results
                can be retrieved.
            next_token: A token to retrieve the next set of results. This value is returned in the response if more
                results are available.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/flows/{flowIdentifier}/executions"),
            path_params=[param[str]("flowIdentifier", flow_identifier)],
            query_params=[
                param[str | None]("flowAliasIdentifier", flow_alias_identifier),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFlowExecutionsResponse],
            error_mapper=list_flow_executions_error_mapper,
            request_options=request_options,
        )

    async def start_flow_execution(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        *,
        body: FlowsAliasesExecutionsRequest | FlowsAliasesExecutionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartFlowExecutionResponse, StartFlowExecutionErrorBody]:
        """Starts an execution of an Amazon Bedrock flow. Unlike flows that run until completion or time out after five
        minutes, flow executions let you run flows asynchronously for longer durations. Flow executions also yield
        control so that your application can perform other tasks. This operation returns an Amazon Resource Name (ARN)
        that you can use to track and manage your flow execution. Flow executions is in preview release for Amazon
        Bedrock and is subject to change.

        Args:
            flow_identifier: The unique identifier of the flow to execute.
            flow_alias_identifier: The unique identifier of the flow alias to use for the flow execution.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions"),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("flowAliasIdentifier", flow_alias_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FlowsAliasesExecutionsRequest | FlowsAliasesExecutionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartFlowExecutionResponse],
            error_mapper=start_flow_execution_error_mapper,
            request_options=request_options,
        )
