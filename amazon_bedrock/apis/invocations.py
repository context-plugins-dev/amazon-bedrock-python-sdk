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
from ..errors.create_invocation_error import CreateInvocationErrorBody, create_invocation_error_mapper
from ..errors.get_agent_card_error import GetAgentCardErrorBody, get_agent_card_error_mapper
from ..errors.invoke_agent_runtime_error import InvokeAgentRuntimeErrorBody, invoke_agent_runtime_error_mapper
from ..errors.list_invocations_error import ListInvocationsErrorBody, list_invocations_error_mapper
from ..models.create_invocation_response import CreateInvocationResponse
from ..models.get_agent_card_response import GetAgentCardResponse
from ..models.invoke_agent_runtime_response import InvokeAgentRuntimeResponse
from ..models.list_invocations_response import ListInvocationsResponse
from ..models.sessions_invocations_request import SessionsInvocationsRequest, SessionsInvocationsRequestDict
from ..server.server import Server


class Invocations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InvocationsWithRawResponse(client, server, auth)

    def create_invocation(
        self,
        session_identifier: str,
        *,
        body: SessionsInvocationsRequest | SessionsInvocationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateInvocationResponse:
        """Creates a new invocation within a session. An invocation groups the related invocation steps that store the
        content from a conversation. For more information about sessions, see Store and retrieve conversation history
        and context with Amazon Bedrock sessions. Related APIs ListInvocations ListSessions GetSession

        Args:
            session_identifier: The unique identifier for the associated session for the invocation. You can specify
                either the session's sessionId or its Amazon Resource Name (ARN).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException; ValidationException ThrottlingException ``error`` is
                ``ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | BedrockAgentRuntimeInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_invocation(session_identifier, body=body, request_options=request_options)
        )

    def get_agent_card(
        self,
        agent_runtime_arn: str,
        *,
        qualifier: str | None = None,
        x_amzn_bedrock_agent_core_runtime_session_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAgentCardResponse:
        """Retrieves the A2A agent card associated with an AgentCore Runtime agent.

        Args:
            agent_runtime_arn: The ARN of the AgentCore Runtime agent for which you want to get the A2A agent card.
            qualifier: Optional qualifier to specify an agent alias, such as prodcode&gt; or dev. If you don't provide a
                value, the DEFAULT alias is used.
            x_amzn_bedrock_agent_core_runtime_session_id: The session ID that the AgentCore Runtime agent is using.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException RetryableConflictException
                RuntimeClientError ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RetryableConflictException | RuntimeClientError | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_agent_card(
                agent_runtime_arn,
                qualifier=qualifier,
                x_amzn_bedrock_agent_core_runtime_session_id=x_amzn_bedrock_agent_core_runtime_session_id,
                request_options=request_options,
            ),
        )

    def invoke_agent_runtime(
        self,
        agent_runtime_arn: str,
        *,
        qualifier: str | None = None,
        account_id: str | None = None,
        accept: str | None = None,
        mcp_session_id: str | None = None,
        x_amzn_bedrock_agent_core_runtime_session_id: str | None = None,
        mcp_protocol_version: str | None = None,
        mcp_method: str | None = None,
        mcp_name: str | None = None,
        x_amzn_bedrock_agent_core_runtime_user_id: str | None = None,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        tracestate: str | None = None,
        baggage: str | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InvokeAgentRuntimeResponse:
        """Sends a request to an agent or tool hosted in an Amazon Bedrock AgentCore Runtime and receives responses in
        real-time. To invoke an agent, you can specify either the AgentCore Runtime ARN or the agent ID with an account
        ID, and provide a payload containing your request. When you use the agent ID instead of the full ARN, you don't
        need to URL-encode the identifier. You can optionally specify a qualifier to target a specific endpoint of the
        agent. This operation supports streaming responses, allowing you to receive partial responses as they become
        available. We recommend using pagination to ensure that the operation returns quickly and successfully when
        processing large responses. For example code, see Invoke an AgentCore Runtime agent. If you're integrating your
        agent with OAuth, you can't use the Amazon Web Services SDK to call InvokeAgentRuntime. Instead, make a HTTPS
        request to InvokeAgentRuntime. For an example, see Authenticate and authorize with Inbound Auth and Outbound
        Auth. To use this operation, you must have the bedrock-agentcore:InvokeAgentRuntime permission. If you are
        making a call to InvokeAgentRuntime on behalf of a user ID with the X-Amzn-Bedrock-AgentCore-Runtime-U

        Args:
            agent_runtime_arn: The identifier of the agent runtime to invoke. You can specify either the full Amazon Web
                Services Resource Name (ARN) or the agent ID. If you use the agent ID, you must also provide the
                accountId query parameter.
            qualifier: The qualifier to use for the agent runtime. This is an endpoint name that points to a specific
                version. If not specified, Amazon Bedrock AgentCore uses the default endpoint of the agent runtime.
            account_id: The identifier of the Amazon Web Services account for the agent runtime resource. This parameter
                is required when you specify an agent ID instead of the full ARN for agentRuntimeArn.
            accept: The desired MIME type for the response from the agent runtime. This tells the agent runtime what
                format to use for the response data. Common values include application/json for JSON data.
            mcp_session_id: The identifier of the MCP session.
            x_amzn_bedrock_agent_core_runtime_session_id: The identifier of the runtime session.
            mcp_protocol_version: The version of the MCP protocol being used.
            mcp_method: The MCP method being invoked. For example, tools/call, resources/read, or prompts/get.
            mcp_name: The name of the MCP resource, tool, or prompt being accessed. The value depends on the method:
                tools/call – The tool name. resources/read – The resource URI. prompts/get – The prompt name.
            x_amzn_bedrock_agent_core_runtime_user_id: The identifier of the runtime user.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            tracestate: The trace state information for distributed tracing.
            baggage: Additional context information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException RetryableConflictException
                RuntimeClientError ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RetryableConflictException | RuntimeClientError | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.invoke_agent_runtime(
                agent_runtime_arn,
                qualifier=qualifier,
                account_id=account_id,
                accept=accept,
                mcp_session_id=mcp_session_id,
                x_amzn_bedrock_agent_core_runtime_session_id=x_amzn_bedrock_agent_core_runtime_session_id,
                mcp_protocol_version=mcp_protocol_version,
                mcp_method=mcp_method,
                mcp_name=mcp_name,
                x_amzn_bedrock_agent_core_runtime_user_id=x_amzn_bedrock_agent_core_runtime_user_id,
                x_amzn_trace_id=x_amzn_trace_id,
                traceparent=traceparent,
                tracestate=tracestate,
                baggage=baggage,
                body=body,
                request_options=request_options,
            ),
        )

    def list_invocations(
        self,
        session_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListInvocationsResponse:
        """Lists all invocations associated with a specific session. For more information about sessions, see Store and
        retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: The unique identifier for the session to list invocations for. You can specify either
                the session's sessionId or its Amazon Resource Name (ARN).
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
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
            self._with_raw_response.list_invocations(
                session_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> InvocationsWithRawResponse:
        return self._with_raw_response


class AsyncInvocations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInvocationsWithRawResponse(client, server, auth)

    async def create_invocation(
        self,
        session_identifier: str,
        *,
        body: SessionsInvocationsRequest | SessionsInvocationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateInvocationResponse:
        """Creates a new invocation within a session. An invocation groups the related invocation steps that store the
        content from a conversation. For more information about sessions, see Store and retrieve conversation history
        and context with Amazon Bedrock sessions. Related APIs ListInvocations ListSessions GetSession

        Args:
            session_identifier: The unique identifier for the associated session for the invocation. You can specify
                either the session's sessionId or its Amazon Resource Name (ARN).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException; ValidationException ThrottlingException ``error`` is
                ``ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | BedrockAgentRuntimeInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_invocation(
                session_identifier, body=body, request_options=request_options
            ),
        )

    async def get_agent_card(
        self,
        agent_runtime_arn: str,
        *,
        qualifier: str | None = None,
        x_amzn_bedrock_agent_core_runtime_session_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAgentCardResponse:
        """Retrieves the A2A agent card associated with an AgentCore Runtime agent.

        Args:
            agent_runtime_arn: The ARN of the AgentCore Runtime agent for which you want to get the A2A agent card.
            qualifier: Optional qualifier to specify an agent alias, such as prodcode&gt; or dev. If you don't provide a
                value, the DEFAULT alias is used.
            x_amzn_bedrock_agent_core_runtime_session_id: The session ID that the AgentCore Runtime agent is using.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException RetryableConflictException
                RuntimeClientError ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RetryableConflictException | RuntimeClientError | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_agent_card(
                agent_runtime_arn,
                qualifier=qualifier,
                x_amzn_bedrock_agent_core_runtime_session_id=x_amzn_bedrock_agent_core_runtime_session_id,
                request_options=request_options,
            ),
        )

    async def invoke_agent_runtime(
        self,
        agent_runtime_arn: str,
        *,
        qualifier: str | None = None,
        account_id: str | None = None,
        accept: str | None = None,
        mcp_session_id: str | None = None,
        x_amzn_bedrock_agent_core_runtime_session_id: str | None = None,
        mcp_protocol_version: str | None = None,
        mcp_method: str | None = None,
        mcp_name: str | None = None,
        x_amzn_bedrock_agent_core_runtime_user_id: str | None = None,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        tracestate: str | None = None,
        baggage: str | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InvokeAgentRuntimeResponse:
        """Sends a request to an agent or tool hosted in an Amazon Bedrock AgentCore Runtime and receives responses in
        real-time. To invoke an agent, you can specify either the AgentCore Runtime ARN or the agent ID with an account
        ID, and provide a payload containing your request. When you use the agent ID instead of the full ARN, you don't
        need to URL-encode the identifier. You can optionally specify a qualifier to target a specific endpoint of the
        agent. This operation supports streaming responses, allowing you to receive partial responses as they become
        available. We recommend using pagination to ensure that the operation returns quickly and successfully when
        processing large responses. For example code, see Invoke an AgentCore Runtime agent. If you're integrating your
        agent with OAuth, you can't use the Amazon Web Services SDK to call InvokeAgentRuntime. Instead, make a HTTPS
        request to InvokeAgentRuntime. For an example, see Authenticate and authorize with Inbound Auth and Outbound
        Auth. To use this operation, you must have the bedrock-agentcore:InvokeAgentRuntime permission. If you are
        making a call to InvokeAgentRuntime on behalf of a user ID with the X-Amzn-Bedrock-AgentCore-Runtime-U

        Args:
            agent_runtime_arn: The identifier of the agent runtime to invoke. You can specify either the full Amazon Web
                Services Resource Name (ARN) or the agent ID. If you use the agent ID, you must also provide the
                accountId query parameter.
            qualifier: The qualifier to use for the agent runtime. This is an endpoint name that points to a specific
                version. If not specified, Amazon Bedrock AgentCore uses the default endpoint of the agent runtime.
            account_id: The identifier of the Amazon Web Services account for the agent runtime resource. This parameter
                is required when you specify an agent ID instead of the full ARN for agentRuntimeArn.
            accept: The desired MIME type for the response from the agent runtime. This tells the agent runtime what
                format to use for the response data. Common values include application/json for JSON data.
            mcp_session_id: The identifier of the MCP session.
            x_amzn_bedrock_agent_core_runtime_session_id: The identifier of the runtime session.
            mcp_protocol_version: The version of the MCP protocol being used.
            mcp_method: The MCP method being invoked. For example, tools/call, resources/read, or prompts/get.
            mcp_name: The name of the MCP resource, tool, or prompt being accessed. The value depends on the method:
                tools/call – The tool name. resources/read – The resource URI. prompts/get – The prompt name.
            x_amzn_bedrock_agent_core_runtime_user_id: The identifier of the runtime user.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            tracestate: The trace state information for distributed tracing.
            baggage: Additional context information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException RetryableConflictException
                RuntimeClientError ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RetryableConflictException | RuntimeClientError | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.invoke_agent_runtime(
                agent_runtime_arn,
                qualifier=qualifier,
                account_id=account_id,
                accept=accept,
                mcp_session_id=mcp_session_id,
                x_amzn_bedrock_agent_core_runtime_session_id=x_amzn_bedrock_agent_core_runtime_session_id,
                mcp_protocol_version=mcp_protocol_version,
                mcp_method=mcp_method,
                mcp_name=mcp_name,
                x_amzn_bedrock_agent_core_runtime_user_id=x_amzn_bedrock_agent_core_runtime_user_id,
                x_amzn_trace_id=x_amzn_trace_id,
                traceparent=traceparent,
                tracestate=tracestate,
                baggage=baggage,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_invocations(
        self,
        session_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListInvocationsResponse:
        """Lists all invocations associated with a specific session. For more information about sessions, see Store and
        retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: The unique identifier for the session to list invocations for. You can specify either
                the session's sessionId or its Amazon Resource Name (ARN).
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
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
            await self._with_raw_response.list_invocations(
                session_identifier, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncInvocationsWithRawResponse:
        return self._with_raw_response


class InvocationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_invocation(
        self,
        session_identifier: str,
        *,
        body: SessionsInvocationsRequest | SessionsInvocationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateInvocationResponse, CreateInvocationErrorBody]:
        """Creates a new invocation within a session. An invocation groups the related invocation steps that store the
        content from a conversation. For more information about sessions, see Store and retrieve conversation history
        and context with Amazon Bedrock sessions. Related APIs ListInvocations ListSessions GetSession

        Args:
            session_identifier: The unique identifier for the associated session for the invocation. You can specify
                either the session's sessionId or its Amazon Resource Name (ARN).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}/invocations/"),
            path_params=[param[str]("sessionIdentifier", session_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SessionsInvocationsRequest | SessionsInvocationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateInvocationResponse],
            error_mapper=create_invocation_error_mapper,
            request_options=request_options,
        )

    def get_agent_card(
        self,
        agent_runtime_arn: str,
        *,
        qualifier: str | None = None,
        x_amzn_bedrock_agent_core_runtime_session_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAgentCardResponse, GetAgentCardErrorBody]:
        """Retrieves the A2A agent card associated with an AgentCore Runtime agent.

        Args:
            agent_runtime_arn: The ARN of the AgentCore Runtime agent for which you want to get the A2A agent card.
            qualifier: Optional qualifier to specify an agent alias, such as prodcode&gt; or dev. If you don't provide a
                value, the DEFAULT alias is used.
            x_amzn_bedrock_agent_core_runtime_session_id: The session ID that the AgentCore Runtime agent is using.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/runtimes/{agentRuntimeArn}/invocations/.well-known/agent-card.json"),
            path_params=[param[str]("agentRuntimeArn", agent_runtime_arn)],
            query_params=[param[str | None]("qualifier", qualifier)],
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Runtime-Session-Id", x_amzn_bedrock_agent_core_runtime_session_id
                ),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAgentCardResponse],
            error_mapper=get_agent_card_error_mapper,
            request_options=request_options,
        )

    def invoke_agent_runtime(
        self,
        agent_runtime_arn: str,
        *,
        qualifier: str | None = None,
        account_id: str | None = None,
        accept: str | None = None,
        mcp_session_id: str | None = None,
        x_amzn_bedrock_agent_core_runtime_session_id: str | None = None,
        mcp_protocol_version: str | None = None,
        mcp_method: str | None = None,
        mcp_name: str | None = None,
        x_amzn_bedrock_agent_core_runtime_user_id: str | None = None,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        tracestate: str | None = None,
        baggage: str | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeAgentRuntimeResponse, InvokeAgentRuntimeErrorBody]:
        """Sends a request to an agent or tool hosted in an Amazon Bedrock AgentCore Runtime and receives responses in
        real-time. To invoke an agent, you can specify either the AgentCore Runtime ARN or the agent ID with an account
        ID, and provide a payload containing your request. When you use the agent ID instead of the full ARN, you don't
        need to URL-encode the identifier. You can optionally specify a qualifier to target a specific endpoint of the
        agent. This operation supports streaming responses, allowing you to receive partial responses as they become
        available. We recommend using pagination to ensure that the operation returns quickly and successfully when
        processing large responses. For example code, see Invoke an AgentCore Runtime agent. If you're integrating your
        agent with OAuth, you can't use the Amazon Web Services SDK to call InvokeAgentRuntime. Instead, make a HTTPS
        request to InvokeAgentRuntime. For an example, see Authenticate and authorize with Inbound Auth and Outbound
        Auth. To use this operation, you must have the bedrock-agentcore:InvokeAgentRuntime permission. If you are
        making a call to InvokeAgentRuntime on behalf of a user ID with the X-Amzn-Bedrock-AgentCore-Runtime-U

        Args:
            agent_runtime_arn: The identifier of the agent runtime to invoke. You can specify either the full Amazon Web
                Services Resource Name (ARN) or the agent ID. If you use the agent ID, you must also provide the
                accountId query parameter.
            qualifier: The qualifier to use for the agent runtime. This is an endpoint name that points to a specific
                version. If not specified, Amazon Bedrock AgentCore uses the default endpoint of the agent runtime.
            account_id: The identifier of the Amazon Web Services account for the agent runtime resource. This parameter
                is required when you specify an agent ID instead of the full ARN for agentRuntimeArn.
            accept: The desired MIME type for the response from the agent runtime. This tells the agent runtime what
                format to use for the response data. Common values include application/json for JSON data.
            mcp_session_id: The identifier of the MCP session.
            x_amzn_bedrock_agent_core_runtime_session_id: The identifier of the runtime session.
            mcp_protocol_version: The version of the MCP protocol being used.
            mcp_method: The MCP method being invoked. For example, tools/call, resources/read, or prompts/get.
            mcp_name: The name of the MCP resource, tool, or prompt being accessed. The value depends on the method:
                tools/call – The tool name. resources/read – The resource URI. prompts/get – The prompt name.
            x_amzn_bedrock_agent_core_runtime_user_id: The identifier of the runtime user.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            tracestate: The trace state information for distributed tracing.
            baggage: Additional context information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runtimes/{agentRuntimeArn}/invocations"),
            path_params=[param[str]("agentRuntimeArn", agent_runtime_arn)],
            query_params=[param[str | None]("qualifier", qualifier), param[str | None]("accountId", account_id)],
            headers=[
                param[str | None]("Accept", accept),
                param[str | None]("Mcp-Session-Id", mcp_session_id),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Runtime-Session-Id", x_amzn_bedrock_agent_core_runtime_session_id
                ),
                param[str | None]("Mcp-Protocol-Version", mcp_protocol_version),
                param[str | None]("Mcp-Method", mcp_method),
                param[str | None]("Mcp-Name", mcp_name),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Runtime-User-Id", x_amzn_bedrock_agent_core_runtime_user_id
                ),
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("traceparent", traceparent),
                param[str | None]("tracestate", tracestate),
                param[str | None]("baggage", baggage),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InvokeAgentRuntimeResponse],
            error_mapper=invoke_agent_runtime_error_mapper,
            request_options=request_options,
        )

    def list_invocations(
        self,
        session_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInvocationsResponse, ListInvocationsErrorBody]:
        """Lists all invocations associated with a specific session. For more information about sessions, see Store and
        retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: The unique identifier for the session to list invocations for. You can specify either
                the session's sessionId or its Amazon Resource Name (ARN).
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}/invocations/"),
            path_params=[param[str]("sessionIdentifier", session_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListInvocationsResponse],
            error_mapper=list_invocations_error_mapper,
            request_options=request_options,
        )


class AsyncInvocationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_invocation(
        self,
        session_identifier: str,
        *,
        body: SessionsInvocationsRequest | SessionsInvocationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateInvocationResponse, CreateInvocationErrorBody]:
        """Creates a new invocation within a session. An invocation groups the related invocation steps that store the
        content from a conversation. For more information about sessions, see Store and retrieve conversation history
        and context with Amazon Bedrock sessions. Related APIs ListInvocations ListSessions GetSession

        Args:
            session_identifier: The unique identifier for the associated session for the invocation. You can specify
                either the session's sessionId or its Amazon Resource Name (ARN).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}/invocations/"),
            path_params=[param[str]("sessionIdentifier", session_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SessionsInvocationsRequest | SessionsInvocationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateInvocationResponse],
            error_mapper=create_invocation_error_mapper,
            request_options=request_options,
        )

    async def get_agent_card(
        self,
        agent_runtime_arn: str,
        *,
        qualifier: str | None = None,
        x_amzn_bedrock_agent_core_runtime_session_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAgentCardResponse, GetAgentCardErrorBody]:
        """Retrieves the A2A agent card associated with an AgentCore Runtime agent.

        Args:
            agent_runtime_arn: The ARN of the AgentCore Runtime agent for which you want to get the A2A agent card.
            qualifier: Optional qualifier to specify an agent alias, such as prodcode&gt; or dev. If you don't provide a
                value, the DEFAULT alias is used.
            x_amzn_bedrock_agent_core_runtime_session_id: The session ID that the AgentCore Runtime agent is using.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/runtimes/{agentRuntimeArn}/invocations/.well-known/agent-card.json"),
            path_params=[param[str]("agentRuntimeArn", agent_runtime_arn)],
            query_params=[param[str | None]("qualifier", qualifier)],
            headers=[
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Runtime-Session-Id", x_amzn_bedrock_agent_core_runtime_session_id
                ),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAgentCardResponse],
            error_mapper=get_agent_card_error_mapper,
            request_options=request_options,
        )

    async def invoke_agent_runtime(
        self,
        agent_runtime_arn: str,
        *,
        qualifier: str | None = None,
        account_id: str | None = None,
        accept: str | None = None,
        mcp_session_id: str | None = None,
        x_amzn_bedrock_agent_core_runtime_session_id: str | None = None,
        mcp_protocol_version: str | None = None,
        mcp_method: str | None = None,
        mcp_name: str | None = None,
        x_amzn_bedrock_agent_core_runtime_user_id: str | None = None,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        tracestate: str | None = None,
        baggage: str | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeAgentRuntimeResponse, InvokeAgentRuntimeErrorBody]:
        """Sends a request to an agent or tool hosted in an Amazon Bedrock AgentCore Runtime and receives responses in
        real-time. To invoke an agent, you can specify either the AgentCore Runtime ARN or the agent ID with an account
        ID, and provide a payload containing your request. When you use the agent ID instead of the full ARN, you don't
        need to URL-encode the identifier. You can optionally specify a qualifier to target a specific endpoint of the
        agent. This operation supports streaming responses, allowing you to receive partial responses as they become
        available. We recommend using pagination to ensure that the operation returns quickly and successfully when
        processing large responses. For example code, see Invoke an AgentCore Runtime agent. If you're integrating your
        agent with OAuth, you can't use the Amazon Web Services SDK to call InvokeAgentRuntime. Instead, make a HTTPS
        request to InvokeAgentRuntime. For an example, see Authenticate and authorize with Inbound Auth and Outbound
        Auth. To use this operation, you must have the bedrock-agentcore:InvokeAgentRuntime permission. If you are
        making a call to InvokeAgentRuntime on behalf of a user ID with the X-Amzn-Bedrock-AgentCore-Runtime-U

        Args:
            agent_runtime_arn: The identifier of the agent runtime to invoke. You can specify either the full Amazon Web
                Services Resource Name (ARN) or the agent ID. If you use the agent ID, you must also provide the
                accountId query parameter.
            qualifier: The qualifier to use for the agent runtime. This is an endpoint name that points to a specific
                version. If not specified, Amazon Bedrock AgentCore uses the default endpoint of the agent runtime.
            account_id: The identifier of the Amazon Web Services account for the agent runtime resource. This parameter
                is required when you specify an agent ID instead of the full ARN for agentRuntimeArn.
            accept: The desired MIME type for the response from the agent runtime. This tells the agent runtime what
                format to use for the response data. Common values include application/json for JSON data.
            mcp_session_id: The identifier of the MCP session.
            x_amzn_bedrock_agent_core_runtime_session_id: The identifier of the runtime session.
            mcp_protocol_version: The version of the MCP protocol being used.
            mcp_method: The MCP method being invoked. For example, tools/call, resources/read, or prompts/get.
            mcp_name: The name of the MCP resource, tool, or prompt being accessed. The value depends on the method:
                tools/call – The tool name. resources/read – The resource URI. prompts/get – The prompt name.
            x_amzn_bedrock_agent_core_runtime_user_id: The identifier of the runtime user.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            tracestate: The trace state information for distributed tracing.
            baggage: Additional context information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runtimes/{agentRuntimeArn}/invocations"),
            path_params=[param[str]("agentRuntimeArn", agent_runtime_arn)],
            query_params=[param[str | None]("qualifier", qualifier), param[str | None]("accountId", account_id)],
            headers=[
                param[str | None]("Accept", accept),
                param[str | None]("Mcp-Session-Id", mcp_session_id),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Runtime-Session-Id", x_amzn_bedrock_agent_core_runtime_session_id
                ),
                param[str | None]("Mcp-Protocol-Version", mcp_protocol_version),
                param[str | None]("Mcp-Method", mcp_method),
                param[str | None]("Mcp-Name", mcp_name),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Runtime-User-Id", x_amzn_bedrock_agent_core_runtime_user_id
                ),
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("traceparent", traceparent),
                param[str | None]("tracestate", tracestate),
                param[str | None]("baggage", baggage),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InvokeAgentRuntimeResponse],
            error_mapper=invoke_agent_runtime_error_mapper,
            request_options=request_options,
        )

    async def list_invocations(
        self,
        session_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInvocationsResponse, ListInvocationsErrorBody]:
        """Lists all invocations associated with a specific session. For more information about sessions, see Store and
        retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: The unique identifier for the session to list invocations for. You can specify either
                the session's sessionId or its Amazon Resource Name (ARN).
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}/invocations/"),
            path_params=[param[str]("sessionIdentifier", session_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListInvocationsResponse],
            error_mapper=list_invocations_error_mapper,
            request_options=request_options,
        )
