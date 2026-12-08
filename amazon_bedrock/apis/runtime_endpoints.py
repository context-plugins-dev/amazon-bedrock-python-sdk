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
from ..errors.create_agent_runtime_endpoint_error import (
    CreateAgentRuntimeEndpointErrorBody,
    create_agent_runtime_endpoint_error_mapper,
)
from ..errors.delete_agent_runtime_endpoint_error import (
    DeleteAgentRuntimeEndpointErrorBody,
    delete_agent_runtime_endpoint_error_mapper,
)
from ..errors.get_agent_runtime_endpoint_error import (
    GetAgentRuntimeEndpointErrorBody,
    get_agent_runtime_endpoint_error_mapper,
)
from ..errors.list_agent_runtime_endpoints_error import (
    ListAgentRuntimeEndpointsErrorBody,
    list_agent_runtime_endpoints_error_mapper,
)
from ..errors.update_agent_runtime_endpoint_error import (
    UpdateAgentRuntimeEndpointErrorBody,
    update_agent_runtime_endpoint_error_mapper,
)
from ..models.create_agent_runtime_endpoint_response import CreateAgentRuntimeEndpointResponse
from ..models.delete_agent_runtime_endpoint_response import DeleteAgentRuntimeEndpointResponse
from ..models.get_agent_runtime_endpoint_response import GetAgentRuntimeEndpointResponse
from ..models.list_agent_runtime_endpoints_response import ListAgentRuntimeEndpointsResponse
from ..models.runtimes_runtime_endpoints_request import (
    RuntimesRuntimeEndpointsRequest,
    RuntimesRuntimeEndpointsRequestDict,
)
from ..models.runtimes_runtime_endpoints_request_update_agent_runtime_endpoint import (
    RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpoint,
    RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpointDict,
)
from ..models.update_agent_runtime_endpoint_response import UpdateAgentRuntimeEndpointResponse
from ..server.server import Server


class RuntimeEndpoints:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RuntimeEndpointsWithRawResponse(client, server, auth)

    def create_agent_runtime_endpoint(
        self,
        agent_runtime_id: str,
        *,
        body: RuntimesRuntimeEndpointsRequest | RuntimesRuntimeEndpointsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAgentRuntimeEndpointResponse:
        """Creates an AgentCore Runtime endpoint.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to create an endpoint for.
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
            self._with_raw_response.create_agent_runtime_endpoint(
                agent_runtime_id, body=body, request_options=request_options
            ),
        )

    def delete_agent_runtime_endpoint(
        self,
        agent_runtime_id: str,
        endpoint_name: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteAgentRuntimeEndpointResponse:
        """Deletes an AgentCore Runtime endpoint.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime associated with the endpoint.
            endpoint_name: The name of the AgentCore Runtime endpoint to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_agent_runtime_endpoint(
                agent_runtime_id, endpoint_name, client_token=client_token, request_options=request_options
            ),
        )

    def get_agent_runtime_endpoint(
        self, agent_runtime_id: str, endpoint_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAgentRuntimeEndpointResponse:
        """Gets information about an Amazon Secure AgentEndpoint.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime associated with the endpoint.
            endpoint_name: The name of the AgentCore Runtime endpoint to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_agent_runtime_endpoint(
                agent_runtime_id, endpoint_name, request_options=request_options
            ),
        )

    def list_agent_runtime_endpoints(
        self,
        agent_runtime_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAgentRuntimeEndpointsResponse:
        """Lists all endpoints for a specific Amazon Secure Agent.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to list endpoints for.
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_agent_runtime_endpoints(
                agent_runtime_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_agent_runtime_endpoint(
        self,
        agent_runtime_id: str,
        endpoint_name: str,
        *,
        body: (
            RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpoint
            | RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpointDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAgentRuntimeEndpointResponse:
        """Updates an existing Amazon Bedrock AgentCore Runtime endpoint.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime associated with the endpoint.
            endpoint_name: The name of the AgentCore Runtime endpoint to update.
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
            self._with_raw_response.update_agent_runtime_endpoint(
                agent_runtime_id, endpoint_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RuntimeEndpointsWithRawResponse:
        return self._with_raw_response


class AsyncRuntimeEndpoints:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRuntimeEndpointsWithRawResponse(client, server, auth)

    async def create_agent_runtime_endpoint(
        self,
        agent_runtime_id: str,
        *,
        body: RuntimesRuntimeEndpointsRequest | RuntimesRuntimeEndpointsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAgentRuntimeEndpointResponse:
        """Creates an AgentCore Runtime endpoint.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to create an endpoint for.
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
            await self._with_raw_response.create_agent_runtime_endpoint(
                agent_runtime_id, body=body, request_options=request_options
            ),
        )

    async def delete_agent_runtime_endpoint(
        self,
        agent_runtime_id: str,
        endpoint_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteAgentRuntimeEndpointResponse:
        """Deletes an AgentCore Runtime endpoint.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime associated with the endpoint.
            endpoint_name: The name of the AgentCore Runtime endpoint to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_agent_runtime_endpoint(
                agent_runtime_id, endpoint_name, client_token=client_token, request_options=request_options
            ),
        )

    async def get_agent_runtime_endpoint(
        self, agent_runtime_id: str, endpoint_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAgentRuntimeEndpointResponse:
        """Gets information about an Amazon Secure AgentEndpoint.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime associated with the endpoint.
            endpoint_name: The name of the AgentCore Runtime endpoint to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_agent_runtime_endpoint(
                agent_runtime_id, endpoint_name, request_options=request_options
            ),
        )

    async def list_agent_runtime_endpoints(
        self,
        agent_runtime_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAgentRuntimeEndpointsResponse:
        """Lists all endpoints for a specific Amazon Secure Agent.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to list endpoints for.
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_agent_runtime_endpoints(
                agent_runtime_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_agent_runtime_endpoint(
        self,
        agent_runtime_id: str,
        endpoint_name: str,
        *,
        body: (
            RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpoint
            | RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpointDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAgentRuntimeEndpointResponse:
        """Updates an existing Amazon Bedrock AgentCore Runtime endpoint.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime associated with the endpoint.
            endpoint_name: The name of the AgentCore Runtime endpoint to update.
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
            await self._with_raw_response.update_agent_runtime_endpoint(
                agent_runtime_id, endpoint_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRuntimeEndpointsWithRawResponse:
        return self._with_raw_response


class RuntimeEndpointsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_agent_runtime_endpoint(
        self,
        agent_runtime_id: str,
        *,
        body: RuntimesRuntimeEndpointsRequest | RuntimesRuntimeEndpointsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAgentRuntimeEndpointResponse, CreateAgentRuntimeEndpointErrorBody]:
        """Creates an AgentCore Runtime endpoint.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to create an endpoint for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/runtimes/{agentRuntimeId}/runtime-endpoints/"
            ),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RuntimesRuntimeEndpointsRequest | RuntimesRuntimeEndpointsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAgentRuntimeEndpointResponse],
            error_mapper=create_agent_runtime_endpoint_error_mapper,
            request_options=request_options,
        )

    def delete_agent_runtime_endpoint(
        self,
        agent_runtime_id: str,
        endpoint_name: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteAgentRuntimeEndpointResponse, DeleteAgentRuntimeEndpointErrorBody]:
        """Deletes an AgentCore Runtime endpoint.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime associated with the endpoint.
            endpoint_name: The name of the AgentCore Runtime endpoint to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/runtimes/{agentRuntimeId}/runtime-endpoints/{endpointName}/"
            ),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id), param[str]("endpointName", endpoint_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteAgentRuntimeEndpointResponse],
            error_mapper=delete_agent_runtime_endpoint_error_mapper,
            request_options=request_options,
        )

    def get_agent_runtime_endpoint(
        self, agent_runtime_id: str, endpoint_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAgentRuntimeEndpointResponse, GetAgentRuntimeEndpointErrorBody]:
        """Gets information about an Amazon Secure AgentEndpoint.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime associated with the endpoint.
            endpoint_name: The name of the AgentCore Runtime endpoint to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/runtimes/{agentRuntimeId}/runtime-endpoints/{endpointName}/"
            ),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id), param[str]("endpointName", endpoint_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAgentRuntimeEndpointResponse],
            error_mapper=get_agent_runtime_endpoint_error_mapper,
            request_options=request_options,
        )

    def list_agent_runtime_endpoints(
        self,
        agent_runtime_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentRuntimeEndpointsResponse, ListAgentRuntimeEndpointsErrorBody]:
        """Lists all endpoints for a specific Amazon Secure Agent.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to list endpoints for.
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/runtimes/{agentRuntimeId}/runtime-endpoints/"
            ),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAgentRuntimeEndpointsResponse],
            error_mapper=list_agent_runtime_endpoints_error_mapper,
            request_options=request_options,
        )

    def update_agent_runtime_endpoint(
        self,
        agent_runtime_id: str,
        endpoint_name: str,
        *,
        body: (
            RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpoint
            | RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpointDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAgentRuntimeEndpointResponse, UpdateAgentRuntimeEndpointErrorBody]:
        """Updates an existing Amazon Bedrock AgentCore Runtime endpoint.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime associated with the endpoint.
            endpoint_name: The name of the AgentCore Runtime endpoint to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/runtimes/{agentRuntimeId}/runtime-endpoints/{endpointName}/"
            ),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id), param[str]("endpointName", endpoint_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpoint
                    | RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpointDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAgentRuntimeEndpointResponse],
            error_mapper=update_agent_runtime_endpoint_error_mapper,
            request_options=request_options,
        )


class AsyncRuntimeEndpointsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_agent_runtime_endpoint(
        self,
        agent_runtime_id: str,
        *,
        body: RuntimesRuntimeEndpointsRequest | RuntimesRuntimeEndpointsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAgentRuntimeEndpointResponse, CreateAgentRuntimeEndpointErrorBody]:
        """Creates an AgentCore Runtime endpoint.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to create an endpoint for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/runtimes/{agentRuntimeId}/runtime-endpoints/"
            ),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RuntimesRuntimeEndpointsRequest | RuntimesRuntimeEndpointsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAgentRuntimeEndpointResponse],
            error_mapper=create_agent_runtime_endpoint_error_mapper,
            request_options=request_options,
        )

    async def delete_agent_runtime_endpoint(
        self,
        agent_runtime_id: str,
        endpoint_name: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteAgentRuntimeEndpointResponse, DeleteAgentRuntimeEndpointErrorBody]:
        """Deletes an AgentCore Runtime endpoint.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime associated with the endpoint.
            endpoint_name: The name of the AgentCore Runtime endpoint to delete.
            client_token: A unique, case-sensitive identifier to ensure idempotency of the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/runtimes/{agentRuntimeId}/runtime-endpoints/{endpointName}/"
            ),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id), param[str]("endpointName", endpoint_name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteAgentRuntimeEndpointResponse],
            error_mapper=delete_agent_runtime_endpoint_error_mapper,
            request_options=request_options,
        )

    async def get_agent_runtime_endpoint(
        self, agent_runtime_id: str, endpoint_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAgentRuntimeEndpointResponse, GetAgentRuntimeEndpointErrorBody]:
        """Gets information about an Amazon Secure AgentEndpoint.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime associated with the endpoint.
            endpoint_name: The name of the AgentCore Runtime endpoint to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/runtimes/{agentRuntimeId}/runtime-endpoints/{endpointName}/"
            ),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id), param[str]("endpointName", endpoint_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAgentRuntimeEndpointResponse],
            error_mapper=get_agent_runtime_endpoint_error_mapper,
            request_options=request_options,
        )

    async def list_agent_runtime_endpoints(
        self,
        agent_runtime_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentRuntimeEndpointsResponse, ListAgentRuntimeEndpointsErrorBody]:
        """Lists all endpoints for a specific Amazon Secure Agent.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime to list endpoints for.
            max_results: The maximum number of results to return in the response.
            next_token: A token to retrieve the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/runtimes/{agentRuntimeId}/runtime-endpoints/"
            ),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAgentRuntimeEndpointsResponse],
            error_mapper=list_agent_runtime_endpoints_error_mapper,
            request_options=request_options,
        )

    async def update_agent_runtime_endpoint(
        self,
        agent_runtime_id: str,
        endpoint_name: str,
        *,
        body: (
            RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpoint
            | RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpointDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAgentRuntimeEndpointResponse, UpdateAgentRuntimeEndpointErrorBody]:
        """Updates an existing Amazon Bedrock AgentCore Runtime endpoint.

        Args:
            agent_runtime_id: The unique identifier of the AgentCore Runtime associated with the endpoint.
            endpoint_name: The name of the AgentCore Runtime endpoint to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/runtimes/{agentRuntimeId}/runtime-endpoints/{endpointName}/"
            ),
            path_params=[param[str]("agentRuntimeId", agent_runtime_id), param[str]("endpointName", endpoint_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpoint
                    | RuntimesRuntimeEndpointsRequestUpdateAgentRuntimeEndpointDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAgentRuntimeEndpointResponse],
            error_mapper=update_agent_runtime_endpoint_error_mapper,
            request_options=request_options,
        )
