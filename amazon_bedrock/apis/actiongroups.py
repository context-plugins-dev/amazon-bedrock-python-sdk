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
from ..errors.create_agent_action_group_error import (
    CreateAgentActionGroupErrorBody,
    create_agent_action_group_error_mapper,
)
from ..errors.delete_agent_action_group_error import (
    DeleteAgentActionGroupErrorBody,
    delete_agent_action_group_error_mapper,
)
from ..errors.get_agent_action_group_error import GetAgentActionGroupErrorBody, get_agent_action_group_error_mapper
from ..errors.list_agent_action_groups_error import (
    ListAgentActionGroupsErrorBody,
    list_agent_action_groups_error_mapper,
)
from ..errors.update_agent_action_group_error import (
    UpdateAgentActionGroupErrorBody,
    update_agent_action_group_error_mapper,
)
from ..models.agents_agentversions_actiongroups_action_group_id_request import (
    AgentsAgentversionsActiongroupsActionGroupIdRequest,
    AgentsAgentversionsActiongroupsActionGroupIdRequestDict,
)
from ..models.agents_agentversions_actiongroups_request import (
    AgentsAgentversionsActiongroupsRequest,
    AgentsAgentversionsActiongroupsRequestDict,
)
from ..models.agents_agentversions_actiongroups_request_list_agent_action_groups import (
    AgentsAgentversionsActiongroupsRequestListAgentActionGroups,
    AgentsAgentversionsActiongroupsRequestListAgentActionGroupsDict,
)
from ..models.create_agent_action_group_response import CreateAgentActionGroupResponse
from ..models.get_agent_action_group_response import GetAgentActionGroupResponse
from ..models.list_agent_action_groups_response import ListAgentActionGroupsResponse
from ..models.update_agent_action_group_response import UpdateAgentActionGroupResponse
from ..server.server import Server


class Actiongroups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ActiongroupsWithRawResponse(client, server, auth)

    def create_agent_action_group(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: AgentsAgentversionsActiongroupsRequest | AgentsAgentversionsActiongroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAgentActionGroupResponse:
        """Creates an action group for an agent. An action group represents the actions that an agent can carry out for
        the customer by defining the APIs that an agent can call and the logic for calling them. To allow your agent to
        request the user for additional information when trying to complete a task, add an action group with the
        parentActionGroupSignature field set to AMAZON.UserInput. To allow your agent to generate, run, and troubleshoot
        code when trying to complete a task, add an action group with the parentActionGroupSignature field set to
        AMAZON.CodeInterpreter. You must leave the description, apiSchema, and actionGroupExecutor fields blank for this
        action group. During orchestration, if your agent determines that it needs to invoke an API in an action group,
        but doesn't have enough information to complete the API request, it will invoke this action group instead and
        return an Observation reprompting the user for more information.

        Args:
            agent_id: The unique identifier of the agent for which to create the action group.
            agent_version: The version of the agent for which to create the action group.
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
            self._with_raw_response.create_agent_action_group(
                agent_id, agent_version, body=body, request_options=request_options
            ),
        )

    def delete_agent_action_group(
        self,
        agent_id: str,
        agent_version: str,
        action_group_id: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an action group in an agent.

        Args:
            agent_id: The unique identifier of the agent that the action group belongs to.
            agent_version: The version of the agent that the action group belongs to.
            action_group_id: The unique identifier of the action group to delete.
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
            self._with_raw_response.delete_agent_action_group(
                agent_id,
                agent_version,
                action_group_id,
                skip_resource_in_use_check=skip_resource_in_use_check,
                request_options=request_options,
            ),
        )

    def get_agent_action_group(
        self,
        agent_id: str,
        agent_version: str,
        action_group_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAgentActionGroupResponse:
        """Gets information about an action group for an agent.

        Args:
            agent_id: The unique identifier of the agent that the action group belongs to.
            agent_version: The version of the agent that the action group belongs to.
            action_group_id: The unique identifier of the action group for which to get information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_agent_action_group(
                agent_id, agent_version, action_group_id, request_options=request_options
            ),
        )

    def list_agent_action_groups(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: (
            AgentsAgentversionsActiongroupsRequestListAgentActionGroups
            | AgentsAgentversionsActiongroupsRequestListAgentActionGroupsDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAgentActionGroupsResponse:
        """Lists the action groups for an agent and information about each one.

        Args:
            agent_id: The unique identifier of the agent.
            agent_version: The version of the agent.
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
            self._with_raw_response.list_agent_action_groups(
                agent_id, agent_version, body=body, request_options=request_options
            ),
        )

    def update_agent_action_group(
        self,
        agent_id: str,
        agent_version: str,
        action_group_id: str,
        *,
        body: (
            AgentsAgentversionsActiongroupsActionGroupIdRequest
            | AgentsAgentversionsActiongroupsActionGroupIdRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAgentActionGroupResponse:
        """Updates the configuration for an action group for an agent.

        Args:
            agent_id: The unique identifier of the agent for which to update the action group.
            agent_version: The unique identifier of the agent version for which to update the action group.
            action_group_id: The unique identifier of the action group.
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
            self._with_raw_response.update_agent_action_group(
                agent_id, agent_version, action_group_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ActiongroupsWithRawResponse:
        return self._with_raw_response


class AsyncActiongroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncActiongroupsWithRawResponse(client, server, auth)

    async def create_agent_action_group(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: AgentsAgentversionsActiongroupsRequest | AgentsAgentversionsActiongroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAgentActionGroupResponse:
        """Creates an action group for an agent. An action group represents the actions that an agent can carry out for
        the customer by defining the APIs that an agent can call and the logic for calling them. To allow your agent to
        request the user for additional information when trying to complete a task, add an action group with the
        parentActionGroupSignature field set to AMAZON.UserInput. To allow your agent to generate, run, and troubleshoot
        code when trying to complete a task, add an action group with the parentActionGroupSignature field set to
        AMAZON.CodeInterpreter. You must leave the description, apiSchema, and actionGroupExecutor fields blank for this
        action group. During orchestration, if your agent determines that it needs to invoke an API in an action group,
        but doesn't have enough information to complete the API request, it will invoke this action group instead and
        return an Observation reprompting the user for more information.

        Args:
            agent_id: The unique identifier of the agent for which to create the action group.
            agent_version: The version of the agent for which to create the action group.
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
            await self._with_raw_response.create_agent_action_group(
                agent_id, agent_version, body=body, request_options=request_options
            ),
        )

    async def delete_agent_action_group(
        self,
        agent_id: str,
        agent_version: str,
        action_group_id: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an action group in an agent.

        Args:
            agent_id: The unique identifier of the agent that the action group belongs to.
            agent_version: The version of the agent that the action group belongs to.
            action_group_id: The unique identifier of the action group to delete.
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
            await self._with_raw_response.delete_agent_action_group(
                agent_id,
                agent_version,
                action_group_id,
                skip_resource_in_use_check=skip_resource_in_use_check,
                request_options=request_options,
            ),
        )

    async def get_agent_action_group(
        self,
        agent_id: str,
        agent_version: str,
        action_group_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAgentActionGroupResponse:
        """Gets information about an action group for an agent.

        Args:
            agent_id: The unique identifier of the agent that the action group belongs to.
            agent_version: The version of the agent that the action group belongs to.
            action_group_id: The unique identifier of the action group for which to get information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_agent_action_group(
                agent_id, agent_version, action_group_id, request_options=request_options
            ),
        )

    async def list_agent_action_groups(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: (
            AgentsAgentversionsActiongroupsRequestListAgentActionGroups
            | AgentsAgentversionsActiongroupsRequestListAgentActionGroupsDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAgentActionGroupsResponse:
        """Lists the action groups for an agent and information about each one.

        Args:
            agent_id: The unique identifier of the agent.
            agent_version: The version of the agent.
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
            await self._with_raw_response.list_agent_action_groups(
                agent_id, agent_version, body=body, request_options=request_options
            ),
        )

    async def update_agent_action_group(
        self,
        agent_id: str,
        agent_version: str,
        action_group_id: str,
        *,
        body: (
            AgentsAgentversionsActiongroupsActionGroupIdRequest
            | AgentsAgentversionsActiongroupsActionGroupIdRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAgentActionGroupResponse:
        """Updates the configuration for an action group for an agent.

        Args:
            agent_id: The unique identifier of the agent for which to update the action group.
            agent_version: The unique identifier of the agent version for which to update the action group.
            action_group_id: The unique identifier of the action group.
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
            await self._with_raw_response.update_agent_action_group(
                agent_id, agent_version, action_group_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncActiongroupsWithRawResponse:
        return self._with_raw_response


class ActiongroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_agent_action_group(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: AgentsAgentversionsActiongroupsRequest | AgentsAgentversionsActiongroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAgentActionGroupResponse, CreateAgentActionGroupErrorBody]:
        """Creates an action group for an agent. An action group represents the actions that an agent can carry out for
        the customer by defining the APIs that an agent can call and the logic for calling them. To allow your agent to
        request the user for additional information when trying to complete a task, add an action group with the
        parentActionGroupSignature field set to AMAZON.UserInput. To allow your agent to generate, run, and troubleshoot
        code when trying to complete a task, add an action group with the parentActionGroupSignature field set to
        AMAZON.CodeInterpreter. You must leave the description, apiSchema, and actionGroupExecutor fields blank for this
        action group. During orchestration, if your agent determines that it needs to invoke an API in an action group,
        but doesn't have enough information to complete the API request, it will invoke this action group instead and
        return an Observation reprompting the user for more information.

        Args:
            agent_id: The unique identifier of the agent for which to create the action group.
            agent_version: The version of the agent for which to create the action group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/actiongroups/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentVersion", agent_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentsAgentversionsActiongroupsRequest | AgentsAgentversionsActiongroupsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAgentActionGroupResponse],
            error_mapper=create_agent_action_group_error_mapper,
            request_options=request_options,
        )

    def delete_agent_action_group(
        self,
        agent_id: str,
        agent_version: str,
        action_group_id: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteAgentActionGroupErrorBody]:
        """Deletes an action group in an agent.

        Args:
            agent_id: The unique identifier of the agent that the action group belongs to.
            agent_version: The version of the agent that the action group belongs to.
            action_group_id: The unique identifier of the action group to delete.
            skip_resource_in_use_check: By default, this value is false and deletion is stopped if the resource is in
                use. If you set it to true, the resource will be deleted even if the resource is in use.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/actiongroups/{actionGroupId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("actionGroupId", action_group_id),
            ],
            query_params=[param[bool | None]("skipResourceInUseCheck", skip_resource_in_use_check)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_agent_action_group_error_mapper,
            request_options=request_options,
        )

    def get_agent_action_group(
        self,
        agent_id: str,
        agent_version: str,
        action_group_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAgentActionGroupResponse, GetAgentActionGroupErrorBody]:
        """Gets information about an action group for an agent.

        Args:
            agent_id: The unique identifier of the agent that the action group belongs to.
            agent_version: The version of the agent that the action group belongs to.
            action_group_id: The unique identifier of the action group for which to get information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/actiongroups/{actionGroupId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("actionGroupId", action_group_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAgentActionGroupResponse],
            error_mapper=get_agent_action_group_error_mapper,
            request_options=request_options,
        )

    def list_agent_action_groups(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: (
            AgentsAgentversionsActiongroupsRequestListAgentActionGroups
            | AgentsAgentversionsActiongroupsRequestListAgentActionGroupsDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentActionGroupsResponse, ListAgentActionGroupsErrorBody]:
        """Lists the action groups for an agent and information about each one.

        Args:
            agent_id: The unique identifier of the agent.
            agent_version: The version of the agent.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/actiongroups/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentVersion", agent_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AgentsAgentversionsActiongroupsRequestListAgentActionGroups
                    | AgentsAgentversionsActiongroupsRequestListAgentActionGroupsDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAgentActionGroupsResponse],
            error_mapper=list_agent_action_groups_error_mapper,
            request_options=request_options,
        )

    def update_agent_action_group(
        self,
        agent_id: str,
        agent_version: str,
        action_group_id: str,
        *,
        body: (
            AgentsAgentversionsActiongroupsActionGroupIdRequest
            | AgentsAgentversionsActiongroupsActionGroupIdRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAgentActionGroupResponse, UpdateAgentActionGroupErrorBody]:
        """Updates the configuration for an action group for an agent.

        Args:
            agent_id: The unique identifier of the agent for which to update the action group.
            agent_version: The unique identifier of the agent version for which to update the action group.
            action_group_id: The unique identifier of the action group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/actiongroups/{actionGroupId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("actionGroupId", action_group_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AgentsAgentversionsActiongroupsActionGroupIdRequest
                    | AgentsAgentversionsActiongroupsActionGroupIdRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAgentActionGroupResponse],
            error_mapper=update_agent_action_group_error_mapper,
            request_options=request_options,
        )


class AsyncActiongroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_agent_action_group(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: AgentsAgentversionsActiongroupsRequest | AgentsAgentversionsActiongroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAgentActionGroupResponse, CreateAgentActionGroupErrorBody]:
        """Creates an action group for an agent. An action group represents the actions that an agent can carry out for
        the customer by defining the APIs that an agent can call and the logic for calling them. To allow your agent to
        request the user for additional information when trying to complete a task, add an action group with the
        parentActionGroupSignature field set to AMAZON.UserInput. To allow your agent to generate, run, and troubleshoot
        code when trying to complete a task, add an action group with the parentActionGroupSignature field set to
        AMAZON.CodeInterpreter. You must leave the description, apiSchema, and actionGroupExecutor fields blank for this
        action group. During orchestration, if your agent determines that it needs to invoke an API in an action group,
        but doesn't have enough information to complete the API request, it will invoke this action group instead and
        return an Observation reprompting the user for more information.

        Args:
            agent_id: The unique identifier of the agent for which to create the action group.
            agent_version: The version of the agent for which to create the action group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/actiongroups/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentVersion", agent_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentsAgentversionsActiongroupsRequest | AgentsAgentversionsActiongroupsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAgentActionGroupResponse],
            error_mapper=create_agent_action_group_error_mapper,
            request_options=request_options,
        )

    async def delete_agent_action_group(
        self,
        agent_id: str,
        agent_version: str,
        action_group_id: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteAgentActionGroupErrorBody]:
        """Deletes an action group in an agent.

        Args:
            agent_id: The unique identifier of the agent that the action group belongs to.
            agent_version: The version of the agent that the action group belongs to.
            action_group_id: The unique identifier of the action group to delete.
            skip_resource_in_use_check: By default, this value is false and deletion is stopped if the resource is in
                use. If you set it to true, the resource will be deleted even if the resource is in use.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/actiongroups/{actionGroupId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("actionGroupId", action_group_id),
            ],
            query_params=[param[bool | None]("skipResourceInUseCheck", skip_resource_in_use_check)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_agent_action_group_error_mapper,
            request_options=request_options,
        )

    async def get_agent_action_group(
        self,
        agent_id: str,
        agent_version: str,
        action_group_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAgentActionGroupResponse, GetAgentActionGroupErrorBody]:
        """Gets information about an action group for an agent.

        Args:
            agent_id: The unique identifier of the agent that the action group belongs to.
            agent_version: The version of the agent that the action group belongs to.
            action_group_id: The unique identifier of the action group for which to get information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/actiongroups/{actionGroupId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("actionGroupId", action_group_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAgentActionGroupResponse],
            error_mapper=get_agent_action_group_error_mapper,
            request_options=request_options,
        )

    async def list_agent_action_groups(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: (
            AgentsAgentversionsActiongroupsRequestListAgentActionGroups
            | AgentsAgentversionsActiongroupsRequestListAgentActionGroupsDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentActionGroupsResponse, ListAgentActionGroupsErrorBody]:
        """Lists the action groups for an agent and information about each one.

        Args:
            agent_id: The unique identifier of the agent.
            agent_version: The version of the agent.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/actiongroups/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentVersion", agent_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AgentsAgentversionsActiongroupsRequestListAgentActionGroups
                    | AgentsAgentversionsActiongroupsRequestListAgentActionGroupsDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAgentActionGroupsResponse],
            error_mapper=list_agent_action_groups_error_mapper,
            request_options=request_options,
        )

    async def update_agent_action_group(
        self,
        agent_id: str,
        agent_version: str,
        action_group_id: str,
        *,
        body: (
            AgentsAgentversionsActiongroupsActionGroupIdRequest
            | AgentsAgentversionsActiongroupsActionGroupIdRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAgentActionGroupResponse, UpdateAgentActionGroupErrorBody]:
        """Updates the configuration for an action group for an agent.

        Args:
            agent_id: The unique identifier of the agent for which to update the action group.
            agent_version: The unique identifier of the agent version for which to update the action group.
            action_group_id: The unique identifier of the action group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/actiongroups/{actionGroupId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("actionGroupId", action_group_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AgentsAgentversionsActiongroupsActionGroupIdRequest
                    | AgentsAgentversionsActiongroupsActionGroupIdRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAgentActionGroupResponse],
            error_mapper=update_agent_action_group_error_mapper,
            request_options=request_options,
        )
