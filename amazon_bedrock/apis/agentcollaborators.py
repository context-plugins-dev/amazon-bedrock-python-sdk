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
from ..errors.associate_agent_collaborator_error import (
    AssociateAgentCollaboratorErrorBody,
    associate_agent_collaborator_error_mapper,
)
from ..errors.disassociate_agent_collaborator_error import (
    DisassociateAgentCollaboratorErrorBody,
    disassociate_agent_collaborator_error_mapper,
)
from ..errors.get_agent_collaborator_error import GetAgentCollaboratorErrorBody, get_agent_collaborator_error_mapper
from ..errors.list_agent_collaborators_error import (
    ListAgentCollaboratorsErrorBody,
    list_agent_collaborators_error_mapper,
)
from ..errors.update_agent_collaborator_error import (
    UpdateAgentCollaboratorErrorBody,
    update_agent_collaborator_error_mapper,
)
from ..models.agents_agentversions_agentcollaborators_collaborator_id_request import (
    AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequest,
    AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequestDict,
)
from ..models.agents_agentversions_agentcollaborators_request import (
    AgentsAgentversionsAgentcollaboratorsRequest,
    AgentsAgentversionsAgentcollaboratorsRequestDict,
)
from ..models.agents_agentversions_agentcollaborators_request_list_agent_collaborators import (
    AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaborators,
    AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaboratorsDict,
)
from ..models.associate_agent_collaborator_response import AssociateAgentCollaboratorResponse
from ..models.get_agent_collaborator_response import GetAgentCollaboratorResponse
from ..models.list_agent_collaborators_response import ListAgentCollaboratorsResponse
from ..models.update_agent_collaborator_response import UpdateAgentCollaboratorResponse
from ..server.server import Server


class Agentcollaborators:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AgentcollaboratorsWithRawResponse(client, server, auth)

    def associate_agent_collaborator(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: (
            AgentsAgentversionsAgentcollaboratorsRequest | AgentsAgentversionsAgentcollaboratorsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateAgentCollaboratorResponse:
        """Makes an agent a collaborator for another agent.

        Args:
            agent_id: The agent's ID.
            agent_version: An agent version.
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
            self._with_raw_response.associate_agent_collaborator(
                agent_id, agent_version, body=body, request_options=request_options
            ),
        )

    def disassociate_agent_collaborator(
        self,
        agent_id: str,
        agent_version: str,
        collaborator_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates an agent collaborator.

        Args:
            agent_id: An agent ID.
            agent_version: The agent's version.
            collaborator_id: The collaborator's ID.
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
            self._with_raw_response.disassociate_agent_collaborator(
                agent_id, agent_version, collaborator_id, request_options=request_options
            ),
        )

    def get_agent_collaborator(
        self,
        agent_id: str,
        agent_version: str,
        collaborator_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAgentCollaboratorResponse:
        """Retrieves information about an agent's collaborator.

        Args:
            agent_id: The agent's ID.
            agent_version: The agent's version.
            collaborator_id: The collaborator's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_agent_collaborator(
                agent_id, agent_version, collaborator_id, request_options=request_options
            ),
        )

    def list_agent_collaborators(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: (
            AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaborators
            | AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaboratorsDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAgentCollaboratorsResponse:
        """Retrieve a list of an agent's collaborators.

        Args:
            agent_id: The agent's ID.
            agent_version: The agent's version.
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
            self._with_raw_response.list_agent_collaborators(
                agent_id, agent_version, body=body, request_options=request_options
            ),
        )

    def update_agent_collaborator(
        self,
        agent_id: str,
        agent_version: str,
        collaborator_id: str,
        *,
        body: (
            AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequest
            | AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAgentCollaboratorResponse:
        """Updates an agent's collaborator.

        Args:
            agent_id: The agent's ID.
            agent_version: The agent's version.
            collaborator_id: The collaborator's ID.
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
            self._with_raw_response.update_agent_collaborator(
                agent_id, agent_version, collaborator_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AgentcollaboratorsWithRawResponse:
        return self._with_raw_response


class AsyncAgentcollaborators:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAgentcollaboratorsWithRawResponse(client, server, auth)

    async def associate_agent_collaborator(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: (
            AgentsAgentversionsAgentcollaboratorsRequest | AgentsAgentversionsAgentcollaboratorsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateAgentCollaboratorResponse:
        """Makes an agent a collaborator for another agent.

        Args:
            agent_id: The agent's ID.
            agent_version: An agent version.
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
            await self._with_raw_response.associate_agent_collaborator(
                agent_id, agent_version, body=body, request_options=request_options
            ),
        )

    async def disassociate_agent_collaborator(
        self,
        agent_id: str,
        agent_version: str,
        collaborator_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates an agent collaborator.

        Args:
            agent_id: An agent ID.
            agent_version: The agent's version.
            collaborator_id: The collaborator's ID.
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
            await self._with_raw_response.disassociate_agent_collaborator(
                agent_id, agent_version, collaborator_id, request_options=request_options
            ),
        )

    async def get_agent_collaborator(
        self,
        agent_id: str,
        agent_version: str,
        collaborator_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAgentCollaboratorResponse:
        """Retrieves information about an agent's collaborator.

        Args:
            agent_id: The agent's ID.
            agent_version: The agent's version.
            collaborator_id: The collaborator's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_agent_collaborator(
                agent_id, agent_version, collaborator_id, request_options=request_options
            ),
        )

    async def list_agent_collaborators(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: (
            AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaborators
            | AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaboratorsDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAgentCollaboratorsResponse:
        """Retrieve a list of an agent's collaborators.

        Args:
            agent_id: The agent's ID.
            agent_version: The agent's version.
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
            await self._with_raw_response.list_agent_collaborators(
                agent_id, agent_version, body=body, request_options=request_options
            ),
        )

    async def update_agent_collaborator(
        self,
        agent_id: str,
        agent_version: str,
        collaborator_id: str,
        *,
        body: (
            AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequest
            | AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAgentCollaboratorResponse:
        """Updates an agent's collaborator.

        Args:
            agent_id: The agent's ID.
            agent_version: The agent's version.
            collaborator_id: The collaborator's ID.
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
            await self._with_raw_response.update_agent_collaborator(
                agent_id, agent_version, collaborator_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAgentcollaboratorsWithRawResponse:
        return self._with_raw_response


class AgentcollaboratorsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_agent_collaborator(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: (
            AgentsAgentversionsAgentcollaboratorsRequest | AgentsAgentversionsAgentcollaboratorsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateAgentCollaboratorResponse, AssociateAgentCollaboratorErrorBody]:
        """Makes an agent a collaborator for another agent.

        Args:
            agent_id: The agent's ID.
            agent_version: An agent version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentVersion", agent_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AgentsAgentversionsAgentcollaboratorsRequest | AgentsAgentversionsAgentcollaboratorsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateAgentCollaboratorResponse],
            error_mapper=associate_agent_collaborator_error_mapper,
            request_options=request_options,
        )

    def disassociate_agent_collaborator(
        self,
        agent_id: str,
        agent_version: str,
        collaborator_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateAgentCollaboratorErrorBody]:
        """Disassociates an agent collaborator.

        Args:
            agent_id: An agent ID.
            agent_version: The agent's version.
            collaborator_id: The collaborator's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/{collaboratorId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("collaboratorId", collaborator_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_agent_collaborator_error_mapper,
            request_options=request_options,
        )

    def get_agent_collaborator(
        self,
        agent_id: str,
        agent_version: str,
        collaborator_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAgentCollaboratorResponse, GetAgentCollaboratorErrorBody]:
        """Retrieves information about an agent's collaborator.

        Args:
            agent_id: The agent's ID.
            agent_version: The agent's version.
            collaborator_id: The collaborator's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/{collaboratorId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("collaboratorId", collaborator_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAgentCollaboratorResponse],
            error_mapper=get_agent_collaborator_error_mapper,
            request_options=request_options,
        )

    def list_agent_collaborators(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: (
            AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaborators
            | AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaboratorsDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentCollaboratorsResponse, ListAgentCollaboratorsErrorBody]:
        """Retrieve a list of an agent's collaborators.

        Args:
            agent_id: The agent's ID.
            agent_version: The agent's version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentVersion", agent_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaborators
                    | AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaboratorsDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAgentCollaboratorsResponse],
            error_mapper=list_agent_collaborators_error_mapper,
            request_options=request_options,
        )

    def update_agent_collaborator(
        self,
        agent_id: str,
        agent_version: str,
        collaborator_id: str,
        *,
        body: (
            AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequest
            | AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAgentCollaboratorResponse, UpdateAgentCollaboratorErrorBody]:
        """Updates an agent's collaborator.

        Args:
            agent_id: The agent's ID.
            agent_version: The agent's version.
            collaborator_id: The collaborator's ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/{collaboratorId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("collaboratorId", collaborator_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequest
                    | AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAgentCollaboratorResponse],
            error_mapper=update_agent_collaborator_error_mapper,
            request_options=request_options,
        )


class AsyncAgentcollaboratorsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_agent_collaborator(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: (
            AgentsAgentversionsAgentcollaboratorsRequest | AgentsAgentversionsAgentcollaboratorsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateAgentCollaboratorResponse, AssociateAgentCollaboratorErrorBody]:
        """Makes an agent a collaborator for another agent.

        Args:
            agent_id: The agent's ID.
            agent_version: An agent version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentVersion", agent_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AgentsAgentversionsAgentcollaboratorsRequest | AgentsAgentversionsAgentcollaboratorsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateAgentCollaboratorResponse],
            error_mapper=associate_agent_collaborator_error_mapper,
            request_options=request_options,
        )

    async def disassociate_agent_collaborator(
        self,
        agent_id: str,
        agent_version: str,
        collaborator_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateAgentCollaboratorErrorBody]:
        """Disassociates an agent collaborator.

        Args:
            agent_id: An agent ID.
            agent_version: The agent's version.
            collaborator_id: The collaborator's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/{collaboratorId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("collaboratorId", collaborator_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_agent_collaborator_error_mapper,
            request_options=request_options,
        )

    async def get_agent_collaborator(
        self,
        agent_id: str,
        agent_version: str,
        collaborator_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAgentCollaboratorResponse, GetAgentCollaboratorErrorBody]:
        """Retrieves information about an agent's collaborator.

        Args:
            agent_id: The agent's ID.
            agent_version: The agent's version.
            collaborator_id: The collaborator's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/{collaboratorId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("collaboratorId", collaborator_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAgentCollaboratorResponse],
            error_mapper=get_agent_collaborator_error_mapper,
            request_options=request_options,
        )

    async def list_agent_collaborators(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: (
            AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaborators
            | AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaboratorsDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentCollaboratorsResponse, ListAgentCollaboratorsErrorBody]:
        """Retrieve a list of an agent's collaborators.

        Args:
            agent_id: The agent's ID.
            agent_version: The agent's version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentVersion", agent_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaborators
                    | AgentsAgentversionsAgentcollaboratorsRequestListAgentCollaboratorsDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAgentCollaboratorsResponse],
            error_mapper=list_agent_collaborators_error_mapper,
            request_options=request_options,
        )

    async def update_agent_collaborator(
        self,
        agent_id: str,
        agent_version: str,
        collaborator_id: str,
        *,
        body: (
            AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequest
            | AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAgentCollaboratorResponse, UpdateAgentCollaboratorErrorBody]:
        """Updates an agent's collaborator.

        Args:
            agent_id: The agent's ID.
            agent_version: The agent's version.
            collaborator_id: The collaborator's ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/agentcollaborators/{collaboratorId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("collaboratorId", collaborator_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequest
                    | AgentsAgentversionsAgentcollaboratorsCollaboratorIdRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAgentCollaboratorResponse],
            error_mapper=update_agent_collaborator_error_mapper,
            request_options=request_options,
        )
