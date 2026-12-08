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
from ..errors.delete_agent_version_error import DeleteAgentVersionErrorBody, delete_agent_version_error_mapper
from ..errors.get_agent_version_error import GetAgentVersionErrorBody, get_agent_version_error_mapper
from ..errors.list_agent_versions_error import ListAgentVersionsErrorBody, list_agent_versions_error_mapper
from ..models.agents_agentversions_request import AgentsAgentversionsRequest, AgentsAgentversionsRequestDict
from ..models.delete_agent_version_response import DeleteAgentVersionResponse
from ..models.get_agent_version_response import GetAgentVersionResponse
from ..models.list_agent_versions_response import ListAgentVersionsResponse
from ..server.server import Server


class Agentversions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AgentversionsWithRawResponse(client, server, auth)

    def delete_agent_version(
        self,
        agent_id: str,
        agent_version: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteAgentVersionResponse:
        """Deletes a version of an agent.

        Args:
            agent_id: The unique identifier of the agent that the version belongs to.
            agent_version: The version of the agent to delete.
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
            self._with_raw_response.delete_agent_version(
                agent_id,
                agent_version,
                skip_resource_in_use_check=skip_resource_in_use_check,
                request_options=request_options,
            ),
        )

    def get_agent_version(
        self, agent_id: str, agent_version: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAgentVersionResponse:
        """Gets details about a version of an agent.

        Args:
            agent_id: The unique identifier of the agent.
            agent_version: The version of the agent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_agent_version(agent_id, agent_version, request_options=request_options)
        )

    def list_agent_versions(
        self,
        agent_id: str,
        *,
        body: AgentsAgentversionsRequest | AgentsAgentversionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAgentVersionsResponse:
        """Lists the versions of an agent and information about each version.

        Args:
            agent_id: The unique identifier of the agent.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_agent_versions(agent_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AgentversionsWithRawResponse:
        return self._with_raw_response


class AsyncAgentversions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAgentversionsWithRawResponse(client, server, auth)

    async def delete_agent_version(
        self,
        agent_id: str,
        agent_version: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteAgentVersionResponse:
        """Deletes a version of an agent.

        Args:
            agent_id: The unique identifier of the agent that the version belongs to.
            agent_version: The version of the agent to delete.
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
            await self._with_raw_response.delete_agent_version(
                agent_id,
                agent_version,
                skip_resource_in_use_check=skip_resource_in_use_check,
                request_options=request_options,
            ),
        )

    async def get_agent_version(
        self, agent_id: str, agent_version: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAgentVersionResponse:
        """Gets details about a version of an agent.

        Args:
            agent_id: The unique identifier of the agent.
            agent_version: The version of the agent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_agent_version(agent_id, agent_version, request_options=request_options)
        )

    async def list_agent_versions(
        self,
        agent_id: str,
        *,
        body: AgentsAgentversionsRequest | AgentsAgentversionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAgentVersionsResponse:
        """Lists the versions of an agent and information about each version.

        Args:
            agent_id: The unique identifier of the agent.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_agent_versions(agent_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAgentversionsWithRawResponse:
        return self._with_raw_response


class AgentversionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_agent_version(
        self,
        agent_id: str,
        agent_version: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteAgentVersionResponse, DeleteAgentVersionErrorBody]:
        """Deletes a version of an agent.

        Args:
            agent_id: The unique identifier of the agent that the version belongs to.
            agent_version: The version of the agent to delete.
            skip_resource_in_use_check: By default, this value is false and deletion is stopped if the resource is in
                use. If you set it to true, the resource will be deleted even if the resource is in use.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentVersion", agent_version)],
            query_params=[param[bool | None]("skipResourceInUseCheck", skip_resource_in_use_check)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteAgentVersionResponse],
            error_mapper=delete_agent_version_error_mapper,
            request_options=request_options,
        )

    def get_agent_version(
        self, agent_id: str, agent_version: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAgentVersionResponse, GetAgentVersionErrorBody]:
        """Gets details about a version of an agent.

        Args:
            agent_id: The unique identifier of the agent.
            agent_version: The version of the agent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentVersion", agent_version)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAgentVersionResponse],
            error_mapper=get_agent_version_error_mapper,
            request_options=request_options,
        )

    def list_agent_versions(
        self,
        agent_id: str,
        *,
        body: AgentsAgentversionsRequest | AgentsAgentversionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentVersionsResponse, ListAgentVersionsErrorBody]:
        """Lists the versions of an agent and information about each version.

        Args:
            agent_id: The unique identifier of the agent.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/{agentId}/agentversions/"),
            path_params=[param[str]("agentId", agent_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentsAgentversionsRequest | AgentsAgentversionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAgentVersionsResponse],
            error_mapper=list_agent_versions_error_mapper,
            request_options=request_options,
        )


class AsyncAgentversionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_agent_version(
        self,
        agent_id: str,
        agent_version: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteAgentVersionResponse, DeleteAgentVersionErrorBody]:
        """Deletes a version of an agent.

        Args:
            agent_id: The unique identifier of the agent that the version belongs to.
            agent_version: The version of the agent to delete.
            skip_resource_in_use_check: By default, this value is false and deletion is stopped if the resource is in
                use. If you set it to true, the resource will be deleted even if the resource is in use.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentVersion", agent_version)],
            query_params=[param[bool | None]("skipResourceInUseCheck", skip_resource_in_use_check)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteAgentVersionResponse],
            error_mapper=delete_agent_version_error_mapper,
            request_options=request_options,
        )

    async def get_agent_version(
        self, agent_id: str, agent_version: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAgentVersionResponse, GetAgentVersionErrorBody]:
        """Gets details about a version of an agent.

        Args:
            agent_id: The unique identifier of the agent.
            agent_version: The version of the agent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentVersion", agent_version)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAgentVersionResponse],
            error_mapper=get_agent_version_error_mapper,
            request_options=request_options,
        )

    async def list_agent_versions(
        self,
        agent_id: str,
        *,
        body: AgentsAgentversionsRequest | AgentsAgentversionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentVersionsResponse, ListAgentVersionsErrorBody]:
        """Lists the versions of an agent and information about each version.

        Args:
            agent_id: The unique identifier of the agent.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/{agentId}/agentversions/"),
            path_params=[param[str]("agentId", agent_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentsAgentversionsRequest | AgentsAgentversionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAgentVersionsResponse],
            error_mapper=list_agent_versions_error_mapper,
            request_options=request_options,
        )
