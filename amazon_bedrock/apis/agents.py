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
from ..errors.create_agent_error import CreateAgentErrorBody, create_agent_error_mapper
from ..errors.delete_agent_error import DeleteAgentErrorBody, delete_agent_error_mapper
from ..errors.get_agent_error import GetAgentErrorBody, get_agent_error_mapper
from ..errors.invoke_inline_agent_error import InvokeInlineAgentErrorBody, invoke_inline_agent_error_mapper
from ..errors.list_agents_error import ListAgentsErrorBody, list_agents_error_mapper
from ..errors.prepare_agent_error import PrepareAgentErrorBody, prepare_agent_error_mapper
from ..errors.update_agent_error import UpdateAgentErrorBody, update_agent_error_mapper
from ..models.agents_request import AgentsRequest, AgentsRequestDict
from ..models.agents_request_invoke_inline_agent import (
    AgentsRequestInvokeInlineAgent,
    AgentsRequestInvokeInlineAgentDict,
)
from ..models.agents_request_list_agents import AgentsRequestListAgents, AgentsRequestListAgentsDict
from ..models.agents_request_update_agent import AgentsRequestUpdateAgent, AgentsRequestUpdateAgentDict
from ..models.create_agent_response import CreateAgentResponse
from ..models.delete_agent_response import DeleteAgentResponse
from ..models.get_agent_response import GetAgentResponse
from ..models.invoke_inline_agent_response import InvokeInlineAgentResponse
from ..models.list_agents_response import ListAgentsResponse
from ..models.prepare_agent_response import PrepareAgentResponse
from ..models.update_agent_response import UpdateAgentResponse
from ..server.server import Server


class Agents:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AgentsWithRawResponse(client, server, auth)

    def create_agent(
        self,
        *,
        body: AgentsRequest | AgentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAgentResponse:
        """Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For
        capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can
        continue to use the service as normal. For more information, see Amazon Bedrock Agents Classic availability
        change. Creates an agent that orchestrates interactions between foundation models, data sources, software
        applications, user conversations, and APIs to carry out tasks to help customers. Specify the following fields
        for security purposes. agentResourceRoleArn – The Amazon Resource Name (ARN) of the role with permissions to
        invoke API operations on an agent. (Optional) customerEncryptionKeyArn – The Amazon Resource Name (ARN) of a KMS
        key to encrypt the creation of the agent. (Optional) idleSessionTTLinSeconds – Specify the number of seconds for
        which the agent should maintain session information. After this time expires, the subsequent InvokeAgent request
        begins a new session. To enable your agent to retain conversational context across multiple sessions, include a
        memoryConfiguration object. For more information, see Configure memory. To override the default prompt behavior
        f

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_agent(body=body, request_options=request_options))

    def delete_agent(
        self,
        agent_id: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteAgentResponse:
        """Deletes an agent.

        Args:
            agent_id: The unique identifier of the agent to delete.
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
            self._with_raw_response.delete_agent(
                agent_id, skip_resource_in_use_check=skip_resource_in_use_check, request_options=request_options
            ),
        )

    def get_agent(self, agent_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetAgentResponse:
        """Gets information about an agent.

        Args:
            agent_id: The unique identifier of the agent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_agent(agent_id, request_options=request_options))

    def invoke_inline_agent(
        self,
        session_id: str,
        *,
        body: AgentsRequestInvokeInlineAgent | AgentsRequestInvokeInlineAgentDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InvokeInlineAgentResponse:
        """Invokes an inline Amazon Bedrock agent using the configurations you provide with the request. Specify the
        following fields for security purposes. (Optional) customerEncryptionKeyArn – The Amazon Resource Name (ARN) of
        a KMS key to encrypt the creation of the agent. (Optional) idleSessionTTLinSeconds – Specify the number of
        seconds for which the agent should maintain session information. After this time expires, the subsequent
        InvokeInlineAgent request begins a new session. To override the default prompt behavior for agent orchestration
        and to use advanced prompts, include a promptOverrideConfiguration object. For more information, see Advanced
        prompts. The agent instructions will not be honored if your agent has only one knowledge base, uses default
        prompts, has no action group, and user input is disabled.

        Args:
            session_id: The unique identifier of the session. Use the same value across requests to continue the same
                conversation.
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
            self._with_raw_response.invoke_inline_agent(session_id, body=body, request_options=request_options)
        )

    def list_agents(
        self,
        *,
        body: AgentsRequestListAgents | AgentsRequestListAgentsDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAgentsResponse:
        """Lists the agents belonging to an account and information about each agent.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_agents(body=body, request_options=request_options))

    def prepare_agent(
        self, agent_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> PrepareAgentResponse:
        """Creates a DRAFT version of the agent that can be used for internal testing.

        Args:
            agent_id: The unique identifier of the agent for which to create a DRAFT version.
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
        return unwrap(self._with_raw_response.prepare_agent(agent_id, request_options=request_options))

    def update_agent(
        self,
        agent_id: str,
        *,
        body: AgentsRequestUpdateAgent | AgentsRequestUpdateAgentDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAgentResponse:
        """Updates the configuration of an agent.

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
        return unwrap(self._with_raw_response.update_agent(agent_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AgentsWithRawResponse:
        return self._with_raw_response


class AsyncAgents:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAgentsWithRawResponse(client, server, auth)

    async def create_agent(
        self,
        *,
        body: AgentsRequest | AgentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAgentResponse:
        """Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For
        capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can
        continue to use the service as normal. For more information, see Amazon Bedrock Agents Classic availability
        change. Creates an agent that orchestrates interactions between foundation models, data sources, software
        applications, user conversations, and APIs to carry out tasks to help customers. Specify the following fields
        for security purposes. agentResourceRoleArn – The Amazon Resource Name (ARN) of the role with permissions to
        invoke API operations on an agent. (Optional) customerEncryptionKeyArn – The Amazon Resource Name (ARN) of a KMS
        key to encrypt the creation of the agent. (Optional) idleSessionTTLinSeconds – Specify the number of seconds for
        which the agent should maintain session information. After this time expires, the subsequent InvokeAgent request
        begins a new session. To enable your agent to retain conversational context across multiple sessions, include a
        memoryConfiguration object. For more information, see Configure memory. To override the default prompt behavior
        f

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_agent(body=body, request_options=request_options))

    async def delete_agent(
        self,
        agent_id: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteAgentResponse:
        """Deletes an agent.

        Args:
            agent_id: The unique identifier of the agent to delete.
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
            await self._with_raw_response.delete_agent(
                agent_id, skip_resource_in_use_check=skip_resource_in_use_check, request_options=request_options
            ),
        )

    async def get_agent(
        self, agent_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAgentResponse:
        """Gets information about an agent.

        Args:
            agent_id: The unique identifier of the agent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_agent(agent_id, request_options=request_options))

    async def invoke_inline_agent(
        self,
        session_id: str,
        *,
        body: AgentsRequestInvokeInlineAgent | AgentsRequestInvokeInlineAgentDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InvokeInlineAgentResponse:
        """Invokes an inline Amazon Bedrock agent using the configurations you provide with the request. Specify the
        following fields for security purposes. (Optional) customerEncryptionKeyArn – The Amazon Resource Name (ARN) of
        a KMS key to encrypt the creation of the agent. (Optional) idleSessionTTLinSeconds – Specify the number of
        seconds for which the agent should maintain session information. After this time expires, the subsequent
        InvokeInlineAgent request begins a new session. To override the default prompt behavior for agent orchestration
        and to use advanced prompts, include a promptOverrideConfiguration object. For more information, see Advanced
        prompts. The agent instructions will not be honored if your agent has only one knowledge base, uses default
        prompts, has no action group, and user input is disabled.

        Args:
            session_id: The unique identifier of the session. Use the same value across requests to continue the same
                conversation.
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
            await self._with_raw_response.invoke_inline_agent(session_id, body=body, request_options=request_options)
        )

    async def list_agents(
        self,
        *,
        body: AgentsRequestListAgents | AgentsRequestListAgentsDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAgentsResponse:
        """Lists the agents belonging to an account and information about each agent.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_agents(body=body, request_options=request_options))

    async def prepare_agent(
        self, agent_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> PrepareAgentResponse:
        """Creates a DRAFT version of the agent that can be used for internal testing.

        Args:
            agent_id: The unique identifier of the agent for which to create a DRAFT version.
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
        return unwrap(await self._with_raw_response.prepare_agent(agent_id, request_options=request_options))

    async def update_agent(
        self,
        agent_id: str,
        *,
        body: AgentsRequestUpdateAgent | AgentsRequestUpdateAgentDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAgentResponse:
        """Updates the configuration of an agent.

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
        return unwrap(await self._with_raw_response.update_agent(agent_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAgentsWithRawResponse:
        return self._with_raw_response


class AgentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_agent(
        self,
        *,
        body: AgentsRequest | AgentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAgentResponse, CreateAgentErrorBody]:
        """Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For
        capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can
        continue to use the service as normal. For more information, see Amazon Bedrock Agents Classic availability
        change. Creates an agent that orchestrates interactions between foundation models, data sources, software
        applications, user conversations, and APIs to carry out tasks to help customers. Specify the following fields
        for security purposes. agentResourceRoleArn – The Amazon Resource Name (ARN) of the role with permissions to
        invoke API operations on an agent. (Optional) customerEncryptionKeyArn – The Amazon Resource Name (ARN) of a KMS
        key to encrypt the creation of the agent. (Optional) idleSessionTTLinSeconds – Specify the number of seconds for
        which the agent should maintain session information. After this time expires, the subsequent InvokeAgent request
        begins a new session. To enable your agent to retain conversational context across multiple sessions, include a
        memoryConfiguration object. For more information, see Configure memory. To override the default prompt behavior
        f

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentsRequest | AgentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAgentResponse],
            error_mapper=create_agent_error_mapper,
            request_options=request_options,
        )

    def delete_agent(
        self,
        agent_id: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteAgentResponse, DeleteAgentErrorBody]:
        """Deletes an agent.

        Args:
            agent_id: The unique identifier of the agent to delete.
            skip_resource_in_use_check: By default, this value is false and deletion is stopped if the resource is in
                use. If you set it to true, the resource will be deleted even if the resource is in use.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/{agentId}/"),
            path_params=[param[str]("agentId", agent_id)],
            query_params=[param[bool | None]("skipResourceInUseCheck", skip_resource_in_use_check)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteAgentResponse],
            error_mapper=delete_agent_error_mapper,
            request_options=request_options,
        )

    def get_agent(
        self, agent_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAgentResponse, GetAgentErrorBody]:
        """Gets information about an agent.

        Args:
            agent_id: The unique identifier of the agent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/{agentId}/"),
            path_params=[param[str]("agentId", agent_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAgentResponse],
            error_mapper=get_agent_error_mapper,
            request_options=request_options,
        )

    def invoke_inline_agent(
        self,
        session_id: str,
        *,
        body: AgentsRequestInvokeInlineAgent | AgentsRequestInvokeInlineAgentDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeInlineAgentResponse, InvokeInlineAgentErrorBody]:
        """Invokes an inline Amazon Bedrock agent using the configurations you provide with the request. Specify the
        following fields for security purposes. (Optional) customerEncryptionKeyArn – The Amazon Resource Name (ARN) of
        a KMS key to encrypt the creation of the agent. (Optional) idleSessionTTLinSeconds – Specify the number of
        seconds for which the agent should maintain session information. After this time expires, the subsequent
        InvokeInlineAgent request begins a new session. To override the default prompt behavior for agent orchestration
        and to use advanced prompts, include a promptOverrideConfiguration object. For more information, see Advanced
        prompts. The agent instructions will not be honored if your agent has only one knowledge base, uses default
        prompts, has no action group, and user input is disabled.

        Args:
            session_id: The unique identifier of the session. Use the same value across requests to continue the same
                conversation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/agents/{sessionId}"),
            path_params=[param[str]("sessionId", session_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentsRequestInvokeInlineAgent | AgentsRequestInvokeInlineAgentDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InvokeInlineAgentResponse],
            error_mapper=invoke_inline_agent_error_mapper,
            request_options=request_options,
        )

    def list_agents(
        self,
        *,
        body: AgentsRequestListAgents | AgentsRequestListAgentsDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentsResponse, ListAgentsErrorBody]:
        """Lists the agents belonging to an account and information about each agent.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentsRequestListAgents | AgentsRequestListAgentsDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAgentsResponse],
            error_mapper=list_agents_error_mapper,
            request_options=request_options,
        )

    def prepare_agent(
        self, agent_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PrepareAgentResponse, PrepareAgentErrorBody]:
        """Creates a DRAFT version of the agent that can be used for internal testing.

        Args:
            agent_id: The unique identifier of the agent for which to create a DRAFT version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/{agentId}/"),
            path_params=[param[str]("agentId", agent_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PrepareAgentResponse],
            error_mapper=prepare_agent_error_mapper,
            request_options=request_options,
        )

    def update_agent(
        self,
        agent_id: str,
        *,
        body: AgentsRequestUpdateAgent | AgentsRequestUpdateAgentDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAgentResponse, UpdateAgentErrorBody]:
        """Updates the configuration of an agent.

        Args:
            agent_id: The unique identifier of the agent.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/{agentId}/"),
            path_params=[param[str]("agentId", agent_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentsRequestUpdateAgent | AgentsRequestUpdateAgentDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAgentResponse],
            error_mapper=update_agent_error_mapper,
            request_options=request_options,
        )


class AsyncAgentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_agent(
        self,
        *,
        body: AgentsRequest | AgentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAgentResponse, CreateAgentErrorBody]:
        """Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For
        capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can
        continue to use the service as normal. For more information, see Amazon Bedrock Agents Classic availability
        change. Creates an agent that orchestrates interactions between foundation models, data sources, software
        applications, user conversations, and APIs to carry out tasks to help customers. Specify the following fields
        for security purposes. agentResourceRoleArn – The Amazon Resource Name (ARN) of the role with permissions to
        invoke API operations on an agent. (Optional) customerEncryptionKeyArn – The Amazon Resource Name (ARN) of a KMS
        key to encrypt the creation of the agent. (Optional) idleSessionTTLinSeconds – Specify the number of seconds for
        which the agent should maintain session information. After this time expires, the subsequent InvokeAgent request
        begins a new session. To enable your agent to retain conversational context across multiple sessions, include a
        memoryConfiguration object. For more information, see Configure memory. To override the default prompt behavior
        f

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentsRequest | AgentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAgentResponse],
            error_mapper=create_agent_error_mapper,
            request_options=request_options,
        )

    async def delete_agent(
        self,
        agent_id: str,
        *,
        skip_resource_in_use_check: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteAgentResponse, DeleteAgentErrorBody]:
        """Deletes an agent.

        Args:
            agent_id: The unique identifier of the agent to delete.
            skip_resource_in_use_check: By default, this value is false and deletion is stopped if the resource is in
                use. If you set it to true, the resource will be deleted even if the resource is in use.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/{agentId}/"),
            path_params=[param[str]("agentId", agent_id)],
            query_params=[param[bool | None]("skipResourceInUseCheck", skip_resource_in_use_check)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteAgentResponse],
            error_mapper=delete_agent_error_mapper,
            request_options=request_options,
        )

    async def get_agent(
        self, agent_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAgentResponse, GetAgentErrorBody]:
        """Gets information about an agent.

        Args:
            agent_id: The unique identifier of the agent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/{agentId}/"),
            path_params=[param[str]("agentId", agent_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAgentResponse],
            error_mapper=get_agent_error_mapper,
            request_options=request_options,
        )

    async def invoke_inline_agent(
        self,
        session_id: str,
        *,
        body: AgentsRequestInvokeInlineAgent | AgentsRequestInvokeInlineAgentDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeInlineAgentResponse, InvokeInlineAgentErrorBody]:
        """Invokes an inline Amazon Bedrock agent using the configurations you provide with the request. Specify the
        following fields for security purposes. (Optional) customerEncryptionKeyArn – The Amazon Resource Name (ARN) of
        a KMS key to encrypt the creation of the agent. (Optional) idleSessionTTLinSeconds – Specify the number of
        seconds for which the agent should maintain session information. After this time expires, the subsequent
        InvokeInlineAgent request begins a new session. To override the default prompt behavior for agent orchestration
        and to use advanced prompts, include a promptOverrideConfiguration object. For more information, see Advanced
        prompts. The agent instructions will not be honored if your agent has only one knowledge base, uses default
        prompts, has no action group, and user input is disabled.

        Args:
            session_id: The unique identifier of the session. Use the same value across requests to continue the same
                conversation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/agents/{sessionId}"),
            path_params=[param[str]("sessionId", session_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentsRequestInvokeInlineAgent | AgentsRequestInvokeInlineAgentDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InvokeInlineAgentResponse],
            error_mapper=invoke_inline_agent_error_mapper,
            request_options=request_options,
        )

    async def list_agents(
        self,
        *,
        body: AgentsRequestListAgents | AgentsRequestListAgentsDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentsResponse, ListAgentsErrorBody]:
        """Lists the agents belonging to an account and information about each agent.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentsRequestListAgents | AgentsRequestListAgentsDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAgentsResponse],
            error_mapper=list_agents_error_mapper,
            request_options=request_options,
        )

    async def prepare_agent(
        self, agent_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[PrepareAgentResponse, PrepareAgentErrorBody]:
        """Creates a DRAFT version of the agent that can be used for internal testing.

        Args:
            agent_id: The unique identifier of the agent for which to create a DRAFT version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/{agentId}/"),
            path_params=[param[str]("agentId", agent_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PrepareAgentResponse],
            error_mapper=prepare_agent_error_mapper,
            request_options=request_options,
        )

    async def update_agent(
        self,
        agent_id: str,
        *,
        body: AgentsRequestUpdateAgent | AgentsRequestUpdateAgentDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAgentResponse, UpdateAgentErrorBody]:
        """Updates the configuration of an agent.

        Args:
            agent_id: The unique identifier of the agent.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/agents/{agentId}/"),
            path_params=[param[str]("agentId", agent_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentsRequestUpdateAgent | AgentsRequestUpdateAgentDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAgentResponse],
            error_mapper=update_agent_error_mapper,
            request_options=request_options,
        )
