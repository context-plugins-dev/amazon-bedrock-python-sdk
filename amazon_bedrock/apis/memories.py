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
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_memory_error import CreateMemoryErrorBody, create_memory_error_mapper
from ..errors.delete_agent_memory_error import DeleteAgentMemoryErrorBody, delete_agent_memory_error_mapper
from ..errors.get_agent_memory_error import GetAgentMemoryErrorBody, get_agent_memory_error_mapper
from ..errors.list_memories_error import ListMemoriesErrorBody, list_memories_error_mapper
from ..models.create_memory_output import CreateMemoryOutput
from ..models.enums.memory_type import MemoryTypeOrStr
from ..models.get_agent_memory_response import GetAgentMemoryResponse
from ..models.list_memories_output import ListMemoriesOutput
from ..models.memories_create_request import MemoriesCreateRequest, MemoriesCreateRequestDict
from ..models.memories_request import MemoriesRequest, MemoriesRequestDict
from ..server.server import Server


class Memories:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MemoriesWithRawResponse(client, server, auth)

    def create_memory(
        self,
        *,
        body: MemoriesCreateRequest | MemoriesCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateMemoryOutput:
        """Creates a new Amazon Bedrock AgentCore Memory resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceException
                ServiceQuotaExceededException ThrottledException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | BedrockAgentcoreControlThrottledException |
                BedrockAgentcoreControlServiceException | RawError``."""
        return unwrap(self._with_raw_response.create_memory(body=body, request_options=request_options))

    def delete_agent_memory(
        self,
        agent_id: str,
        agent_alias_id: str,
        *,
        memory_id: str | None = None,
        session_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes memory from the specified memory identifier.

        Args:
            agent_id: The unique identifier of the agent to which the alias belongs.
            agent_alias_id: The unique identifier of an alias of an agent.
            memory_id: The unique identifier of the memory.
            session_id: The unique session identifier of the memory.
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
            self._with_raw_response.delete_agent_memory(
                agent_id, agent_alias_id, memory_id=memory_id, session_id=session_id, request_options=request_options
            ),
        )

    def get_agent_memory(
        self,
        agent_id: str,
        agent_alias_id: str,
        memory_type: MemoryTypeOrStr,
        memory_id: str,
        *,
        next_token: str | None = None,
        max_items: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAgentMemoryResponse:
        """Gets the sessions stored in the memory of the agent.

        Args:
            agent_id: The unique identifier of the agent to which the alias belongs.
            agent_alias_id: The unique identifier of an alias of an agent.
            memory_type: The type of memory.
            memory_id: The unique identifier of the memory.
            next_token: If the total number of results is greater than the maxItems value provided in the request, enter
                the token returned in the nextToken field in the response in this field to return the next batch of
                results.
            max_items: The maximum number of items to return in the response. If the total number of results is greater
                than this value, use the token returned in the response in the nextToken field when making another
                request to return the next batch of results.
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
            self._with_raw_response.get_agent_memory(
                agent_id,
                agent_alias_id,
                memory_type,
                memory_id,
                next_token=next_token,
                max_items=max_items,
                request_options=request_options,
            ),
        )

    def list_memories(
        self,
        *,
        body: MemoriesRequest | MemoriesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMemoriesOutput:
        """Lists the available Amazon Bedrock AgentCore Memory resources in the current Amazon Web Services Region.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceException ThrottledException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | BedrockAgentcoreControlThrottledException |
                BedrockAgentcoreControlServiceException | RawError``."""
        return unwrap(self._with_raw_response.list_memories(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> MemoriesWithRawResponse:
        return self._with_raw_response


class AsyncMemories:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMemoriesWithRawResponse(client, server, auth)

    async def create_memory(
        self,
        *,
        body: MemoriesCreateRequest | MemoriesCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateMemoryOutput:
        """Creates a new Amazon Bedrock AgentCore Memory resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceException
                ServiceQuotaExceededException ThrottledException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | BedrockAgentcoreControlThrottledException |
                BedrockAgentcoreControlServiceException | RawError``."""
        return unwrap(await self._with_raw_response.create_memory(body=body, request_options=request_options))

    async def delete_agent_memory(
        self,
        agent_id: str,
        agent_alias_id: str,
        *,
        memory_id: str | None = None,
        session_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes memory from the specified memory identifier.

        Args:
            agent_id: The unique identifier of the agent to which the alias belongs.
            agent_alias_id: The unique identifier of an alias of an agent.
            memory_id: The unique identifier of the memory.
            session_id: The unique session identifier of the memory.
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
            await self._with_raw_response.delete_agent_memory(
                agent_id, agent_alias_id, memory_id=memory_id, session_id=session_id, request_options=request_options
            ),
        )

    async def get_agent_memory(
        self,
        agent_id: str,
        agent_alias_id: str,
        memory_type: MemoryTypeOrStr,
        memory_id: str,
        *,
        next_token: str | None = None,
        max_items: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAgentMemoryResponse:
        """Gets the sessions stored in the memory of the agent.

        Args:
            agent_id: The unique identifier of the agent to which the alias belongs.
            agent_alias_id: The unique identifier of an alias of an agent.
            memory_type: The type of memory.
            memory_id: The unique identifier of the memory.
            next_token: If the total number of results is greater than the maxItems value provided in the request, enter
                the token returned in the nextToken field in the response in this field to return the next batch of
                results.
            max_items: The maximum number of items to return in the response. If the total number of results is greater
                than this value, use the token returned in the response in the nextToken field when making another
                request to return the next batch of results.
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
            await self._with_raw_response.get_agent_memory(
                agent_id,
                agent_alias_id,
                memory_type,
                memory_id,
                next_token=next_token,
                max_items=max_items,
                request_options=request_options,
            ),
        )

    async def list_memories(
        self,
        *,
        body: MemoriesRequest | MemoriesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMemoriesOutput:
        """Lists the available Amazon Bedrock AgentCore Memory resources in the current Amazon Web Services Region.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceException ThrottledException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | BedrockAgentcoreControlThrottledException |
                BedrockAgentcoreControlServiceException | RawError``."""
        return unwrap(await self._with_raw_response.list_memories(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMemoriesWithRawResponse:
        return self._with_raw_response


class MemoriesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_memory(
        self,
        *,
        body: MemoriesCreateRequest | MemoriesCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMemoryOutput, CreateMemoryErrorBody]:
        """Creates a new Amazon Bedrock AgentCore Memory resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/memories/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesCreateRequest | MemoriesCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateMemoryOutput],
            error_mapper=create_memory_error_mapper,
            request_options=request_options,
        )

    def delete_agent_memory(
        self,
        agent_id: str,
        agent_alias_id: str,
        *,
        memory_id: str | None = None,
        session_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteAgentMemoryErrorBody]:
        """Deletes memory from the specified memory identifier.

        Args:
            agent_id: The unique identifier of the agent to which the alias belongs.
            agent_alias_id: The unique identifier of an alias of an agent.
            memory_id: The unique identifier of the memory.
            session_id: The unique session identifier of the memory.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/agents/{agentId}/agentAliases/{agentAliasId}/memories"),
            path_params=[param[str]("agentId", agent_id), param[str]("agentAliasId", agent_alias_id)],
            query_params=[param[str | None]("memoryId", memory_id), param[str | None]("sessionId", session_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_agent_memory_error_mapper,
            request_options=request_options,
        )

    def get_agent_memory(
        self,
        agent_id: str,
        agent_alias_id: str,
        memory_type: MemoryTypeOrStr,
        memory_id: str,
        *,
        next_token: str | None = None,
        max_items: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAgentMemoryResponse, GetAgentMemoryErrorBody]:
        """Gets the sessions stored in the memory of the agent.

        Args:
            agent_id: The unique identifier of the agent to which the alias belongs.
            agent_alias_id: The unique identifier of an alias of an agent.
            memory_type: The type of memory.
            memory_id: The unique identifier of the memory.
            next_token: If the total number of results is greater than the maxItems value provided in the request, enter
                the token returned in the nextToken field in the response in this field to return the next batch of
                results.
            max_items: The maximum number of items to return in the response. If the total number of results is greater
                than this value, use the token returned in the response in the nextToken field when making another
                request to return the next batch of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/agents/{agentId}/agentAliases/{agentAliasId}/memories"),
            path_params=[param[str]("agentId", agent_id), param[str]("agentAliasId", agent_alias_id)],
            query_params=[
                param[MemoryTypeOrStr]("memoryType", memory_type),
                param[str]("memoryId", memory_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxItems", max_items),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAgentMemoryResponse],
            error_mapper=get_agent_memory_error_mapper,
            request_options=request_options,
        )

    def list_memories(
        self,
        *,
        body: MemoriesRequest | MemoriesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMemoriesOutput, ListMemoriesErrorBody]:
        """Lists the available Amazon Bedrock AgentCore Memory resources in the current Amazon Web Services Region.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/memories/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesRequest | MemoriesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMemoriesOutput],
            error_mapper=list_memories_error_mapper,
            request_options=request_options,
        )


class AsyncMemoriesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_memory(
        self,
        *,
        body: MemoriesCreateRequest | MemoriesCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMemoryOutput, CreateMemoryErrorBody]:
        """Creates a new Amazon Bedrock AgentCore Memory resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/memories/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesCreateRequest | MemoriesCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateMemoryOutput],
            error_mapper=create_memory_error_mapper,
            request_options=request_options,
        )

    async def delete_agent_memory(
        self,
        agent_id: str,
        agent_alias_id: str,
        *,
        memory_id: str | None = None,
        session_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteAgentMemoryErrorBody]:
        """Deletes memory from the specified memory identifier.

        Args:
            agent_id: The unique identifier of the agent to which the alias belongs.
            agent_alias_id: The unique identifier of an alias of an agent.
            memory_id: The unique identifier of the memory.
            session_id: The unique session identifier of the memory.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/agents/{agentId}/agentAliases/{agentAliasId}/memories"),
            path_params=[param[str]("agentId", agent_id), param[str]("agentAliasId", agent_alias_id)],
            query_params=[param[str | None]("memoryId", memory_id), param[str | None]("sessionId", session_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_agent_memory_error_mapper,
            request_options=request_options,
        )

    async def get_agent_memory(
        self,
        agent_id: str,
        agent_alias_id: str,
        memory_type: MemoryTypeOrStr,
        memory_id: str,
        *,
        next_token: str | None = None,
        max_items: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAgentMemoryResponse, GetAgentMemoryErrorBody]:
        """Gets the sessions stored in the memory of the agent.

        Args:
            agent_id: The unique identifier of the agent to which the alias belongs.
            agent_alias_id: The unique identifier of an alias of an agent.
            memory_type: The type of memory.
            memory_id: The unique identifier of the memory.
            next_token: If the total number of results is greater than the maxItems value provided in the request, enter
                the token returned in the nextToken field in the response in this field to return the next batch of
                results.
            max_items: The maximum number of items to return in the response. If the total number of results is greater
                than this value, use the token returned in the response in the nextToken field when making another
                request to return the next batch of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/agents/{agentId}/agentAliases/{agentAliasId}/memories"),
            path_params=[param[str]("agentId", agent_id), param[str]("agentAliasId", agent_alias_id)],
            query_params=[
                param[MemoryTypeOrStr]("memoryType", memory_type),
                param[str]("memoryId", memory_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxItems", max_items),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAgentMemoryResponse],
            error_mapper=get_agent_memory_error_mapper,
            request_options=request_options,
        )

    async def list_memories(
        self,
        *,
        body: MemoriesRequest | MemoriesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMemoriesOutput, ListMemoriesErrorBody]:
        """Lists the available Amazon Bedrock AgentCore Memory resources in the current Amazon Web Services Region.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/memories/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesRequest | MemoriesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMemoriesOutput],
            error_mapper=list_memories_error_mapper,
            request_options=request_options,
        )
