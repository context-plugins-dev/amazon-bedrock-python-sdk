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
from ..errors.create_agent_alias_error import CreateAgentAliasErrorBody, create_agent_alias_error_mapper
from ..errors.delete_agent_alias_error import DeleteAgentAliasErrorBody, delete_agent_alias_error_mapper
from ..errors.get_agent_alias_error import GetAgentAliasErrorBody, get_agent_alias_error_mapper
from ..errors.list_agent_aliases_error import ListAgentAliasesErrorBody, list_agent_aliases_error_mapper
from ..errors.update_agent_alias_error import UpdateAgentAliasErrorBody, update_agent_alias_error_mapper
from ..models.agents_agentaliases_request import AgentsAgentaliasesRequest, AgentsAgentaliasesRequestDict
from ..models.agents_agentaliases_request_list_agent_aliases import (
    AgentsAgentaliasesRequestListAgentAliases,
    AgentsAgentaliasesRequestListAgentAliasesDict,
)
from ..models.agents_agentaliases_request_update_agent_alias import (
    AgentsAgentaliasesRequestUpdateAgentAlias,
    AgentsAgentaliasesRequestUpdateAgentAliasDict,
)
from ..models.create_agent_alias_response import CreateAgentAliasResponse
from ..models.delete_agent_alias_response import DeleteAgentAliasResponse
from ..models.get_agent_alias_response import GetAgentAliasResponse
from ..models.list_agent_aliases_response import ListAgentAliasesResponse
from ..models.update_agent_alias_response import UpdateAgentAliasResponse
from ..server.server import Server


class Agentaliases:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AgentaliasesWithRawResponse(client, server, auth)

    def create_agent_alias(
        self,
        agent_id: str,
        *,
        body: AgentsAgentaliasesRequest | AgentsAgentaliasesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAgentAliasResponse:
        """Creates an alias of an agent that can be used to deploy the agent.

        Args:
            agent_id: The unique identifier of the agent.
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
        return unwrap(self._with_raw_response.create_agent_alias(agent_id, body=body, request_options=request_options))

    def delete_agent_alias(
        self, agent_id: str, agent_alias_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteAgentAliasResponse:
        """Deletes an alias of an agent.

        Args:
            agent_id: The unique identifier of the agent that the alias belongs to.
            agent_alias_id: The unique identifier of the alias to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_agent_alias(agent_id, agent_alias_id, request_options=request_options)
        )

    def get_agent_alias(
        self, agent_id: str, agent_alias_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAgentAliasResponse:
        """Gets information about an alias of an agent.

        Args:
            agent_id: The unique identifier of the agent to which the alias to get information belongs.
            agent_alias_id: The unique identifier of the alias for which to get information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_agent_alias(agent_id, agent_alias_id, request_options=request_options)
        )

    def list_agent_aliases(
        self,
        agent_id: str,
        *,
        body: AgentsAgentaliasesRequestListAgentAliases | AgentsAgentaliasesRequestListAgentAliasesDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAgentAliasesResponse:
        """Lists the aliases of an agent and information about each one.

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
        return unwrap(self._with_raw_response.list_agent_aliases(agent_id, body=body, request_options=request_options))

    def update_agent_alias(
        self,
        agent_id: str,
        agent_alias_id: str,
        *,
        body: AgentsAgentaliasesRequestUpdateAgentAlias | AgentsAgentaliasesRequestUpdateAgentAliasDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAgentAliasResponse:
        """Updates configurations for an alias of an agent.

        Args:
            agent_id: The unique identifier of the agent.
            agent_alias_id: The unique identifier of the alias.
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
            self._with_raw_response.update_agent_alias(
                agent_id, agent_alias_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AgentaliasesWithRawResponse:
        return self._with_raw_response


class AsyncAgentaliases:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAgentaliasesWithRawResponse(client, server, auth)

    async def create_agent_alias(
        self,
        agent_id: str,
        *,
        body: AgentsAgentaliasesRequest | AgentsAgentaliasesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAgentAliasResponse:
        """Creates an alias of an agent that can be used to deploy the agent.

        Args:
            agent_id: The unique identifier of the agent.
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
            await self._with_raw_response.create_agent_alias(agent_id, body=body, request_options=request_options)
        )

    async def delete_agent_alias(
        self, agent_id: str, agent_alias_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteAgentAliasResponse:
        """Deletes an alias of an agent.

        Args:
            agent_id: The unique identifier of the agent that the alias belongs to.
            agent_alias_id: The unique identifier of the alias to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_agent_alias(agent_id, agent_alias_id, request_options=request_options)
        )

    async def get_agent_alias(
        self, agent_id: str, agent_alias_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAgentAliasResponse:
        """Gets information about an alias of an agent.

        Args:
            agent_id: The unique identifier of the agent to which the alias to get information belongs.
            agent_alias_id: The unique identifier of the alias for which to get information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_agent_alias(agent_id, agent_alias_id, request_options=request_options)
        )

    async def list_agent_aliases(
        self,
        agent_id: str,
        *,
        body: AgentsAgentaliasesRequestListAgentAliases | AgentsAgentaliasesRequestListAgentAliasesDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAgentAliasesResponse:
        """Lists the aliases of an agent and information about each one.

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
            await self._with_raw_response.list_agent_aliases(agent_id, body=body, request_options=request_options)
        )

    async def update_agent_alias(
        self,
        agent_id: str,
        agent_alias_id: str,
        *,
        body: AgentsAgentaliasesRequestUpdateAgentAlias | AgentsAgentaliasesRequestUpdateAgentAliasDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAgentAliasResponse:
        """Updates configurations for an alias of an agent.

        Args:
            agent_id: The unique identifier of the agent.
            agent_alias_id: The unique identifier of the alias.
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
            await self._with_raw_response.update_agent_alias(
                agent_id, agent_alias_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAgentaliasesWithRawResponse:
        return self._with_raw_response


class AgentaliasesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_agent_alias(
        self,
        agent_id: str,
        *,
        body: AgentsAgentaliasesRequest | AgentsAgentaliasesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAgentAliasResponse, CreateAgentAliasErrorBody]:
        """Creates an alias of an agent that can be used to deploy the agent.

        Args:
            agent_id: The unique identifier of the agent.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/{agentId}/agentaliases/"),
            path_params=[param[str]("agentId", agent_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentsAgentaliasesRequest | AgentsAgentaliasesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAgentAliasResponse],
            error_mapper=create_agent_alias_error_mapper,
            request_options=request_options,
        )

    def delete_agent_alias(
        self, agent_id: str, agent_alias_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteAgentAliasResponse, DeleteAgentAliasErrorBody]:
        """Deletes an alias of an agent.

        Args:
            agent_id: The unique identifier of the agent that the alias belongs to.
            agent_alias_id: The unique identifier of the alias to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentaliases/{agentAliasId}/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentAliasId", agent_alias_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteAgentAliasResponse],
            error_mapper=delete_agent_alias_error_mapper,
            request_options=request_options,
        )

    def get_agent_alias(
        self, agent_id: str, agent_alias_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAgentAliasResponse, GetAgentAliasErrorBody]:
        """Gets information about an alias of an agent.

        Args:
            agent_id: The unique identifier of the agent to which the alias to get information belongs.
            agent_alias_id: The unique identifier of the alias for which to get information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentaliases/{agentAliasId}/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentAliasId", agent_alias_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAgentAliasResponse],
            error_mapper=get_agent_alias_error_mapper,
            request_options=request_options,
        )

    def list_agent_aliases(
        self,
        agent_id: str,
        *,
        body: AgentsAgentaliasesRequestListAgentAliases | AgentsAgentaliasesRequestListAgentAliasesDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentAliasesResponse, ListAgentAliasesErrorBody]:
        """Lists the aliases of an agent and information about each one.

        Args:
            agent_id: The unique identifier of the agent.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/{agentId}/agentaliases/"),
            path_params=[param[str]("agentId", agent_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AgentsAgentaliasesRequestListAgentAliases | AgentsAgentaliasesRequestListAgentAliasesDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAgentAliasesResponse],
            error_mapper=list_agent_aliases_error_mapper,
            request_options=request_options,
        )

    def update_agent_alias(
        self,
        agent_id: str,
        agent_alias_id: str,
        *,
        body: AgentsAgentaliasesRequestUpdateAgentAlias | AgentsAgentaliasesRequestUpdateAgentAliasDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAgentAliasResponse, UpdateAgentAliasErrorBody]:
        """Updates configurations for an alias of an agent.

        Args:
            agent_id: The unique identifier of the agent.
            agent_alias_id: The unique identifier of the alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentaliases/{agentAliasId}/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentAliasId", agent_alias_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AgentsAgentaliasesRequestUpdateAgentAlias | AgentsAgentaliasesRequestUpdateAgentAliasDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAgentAliasResponse],
            error_mapper=update_agent_alias_error_mapper,
            request_options=request_options,
        )


class AsyncAgentaliasesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_agent_alias(
        self,
        agent_id: str,
        *,
        body: AgentsAgentaliasesRequest | AgentsAgentaliasesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAgentAliasResponse, CreateAgentAliasErrorBody]:
        """Creates an alias of an agent that can be used to deploy the agent.

        Args:
            agent_id: The unique identifier of the agent.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/{agentId}/agentaliases/"),
            path_params=[param[str]("agentId", agent_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentsAgentaliasesRequest | AgentsAgentaliasesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAgentAliasResponse],
            error_mapper=create_agent_alias_error_mapper,
            request_options=request_options,
        )

    async def delete_agent_alias(
        self, agent_id: str, agent_alias_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteAgentAliasResponse, DeleteAgentAliasErrorBody]:
        """Deletes an alias of an agent.

        Args:
            agent_id: The unique identifier of the agent that the alias belongs to.
            agent_alias_id: The unique identifier of the alias to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentaliases/{agentAliasId}/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentAliasId", agent_alias_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteAgentAliasResponse],
            error_mapper=delete_agent_alias_error_mapper,
            request_options=request_options,
        )

    async def get_agent_alias(
        self, agent_id: str, agent_alias_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAgentAliasResponse, GetAgentAliasErrorBody]:
        """Gets information about an alias of an agent.

        Args:
            agent_id: The unique identifier of the agent to which the alias to get information belongs.
            agent_alias_id: The unique identifier of the alias for which to get information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentaliases/{agentAliasId}/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentAliasId", agent_alias_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAgentAliasResponse],
            error_mapper=get_agent_alias_error_mapper,
            request_options=request_options,
        )

    async def list_agent_aliases(
        self,
        agent_id: str,
        *,
        body: AgentsAgentaliasesRequestListAgentAliases | AgentsAgentaliasesRequestListAgentAliasesDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentAliasesResponse, ListAgentAliasesErrorBody]:
        """Lists the aliases of an agent and information about each one.

        Args:
            agent_id: The unique identifier of the agent.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/{agentId}/agentaliases/"),
            path_params=[param[str]("agentId", agent_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AgentsAgentaliasesRequestListAgentAliases | AgentsAgentaliasesRequestListAgentAliasesDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAgentAliasesResponse],
            error_mapper=list_agent_aliases_error_mapper,
            request_options=request_options,
        )

    async def update_agent_alias(
        self,
        agent_id: str,
        agent_alias_id: str,
        *,
        body: AgentsAgentaliasesRequestUpdateAgentAlias | AgentsAgentaliasesRequestUpdateAgentAliasDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAgentAliasResponse, UpdateAgentAliasErrorBody]:
        """Updates configurations for an alias of an agent.

        Args:
            agent_id: The unique identifier of the agent.
            agent_alias_id: The unique identifier of the alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentaliases/{agentAliasId}/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentAliasId", agent_alias_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AgentsAgentaliasesRequestUpdateAgentAlias | AgentsAgentaliasesRequestUpdateAgentAliasDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAgentAliasResponse],
            error_mapper=update_agent_alias_error_mapper,
            request_options=request_options,
        )
