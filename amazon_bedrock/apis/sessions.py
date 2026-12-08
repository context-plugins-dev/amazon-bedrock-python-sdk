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
from ..errors.create_session_error import CreateSessionErrorBody, create_session_error_mapper
from ..errors.delete_capacity_provider_session_error import (
    DeleteCapacityProviderSessionErrorBody,
    delete_capacity_provider_session_error_mapper,
)
from ..errors.delete_session_error import DeleteSessionErrorBody, delete_session_error_mapper
from ..errors.end_session_error import EndSessionErrorBody, end_session_error_mapper
from ..errors.get_browser_session_error import GetBrowserSessionErrorBody, get_browser_session_error_mapper
from ..errors.get_code_interpreter_session_error import (
    GetCodeInterpreterSessionErrorBody,
    get_code_interpreter_session_error_mapper,
)
from ..errors.get_session_error import GetSessionErrorBody, get_session_error_mapper
from ..errors.invoke_browser_error import InvokeBrowserErrorBody, invoke_browser_error_mapper
from ..errors.list_browser_sessions_error import ListBrowserSessionsErrorBody, list_browser_sessions_error_mapper
from ..errors.list_code_interpreter_sessions_error import (
    ListCodeInterpreterSessionsErrorBody,
    list_code_interpreter_sessions_error_mapper,
)
from ..errors.list_events_error import ListEventsErrorBody, list_events_error_mapper
from ..errors.list_sessions_amazon_bedrock_sessions_api_error import (
    ListSessionsAmazonBedrockSessionsApiErrorBody,
    list_sessions_amazon_bedrock_sessions_api_error_mapper,
)
from ..errors.list_sessions_error import ListSessionsErrorBody, list_sessions_error_mapper
from ..errors.start_browser_session_error import StartBrowserSessionErrorBody, start_browser_session_error_mapper
from ..errors.start_code_interpreter_session_error import (
    StartCodeInterpreterSessionErrorBody,
    start_code_interpreter_session_error_mapper,
)
from ..errors.stop_browser_session_error import StopBrowserSessionErrorBody, stop_browser_session_error_mapper
from ..errors.stop_code_interpreter_session_error import (
    StopCodeInterpreterSessionErrorBody,
    stop_code_interpreter_session_error_mapper,
)
from ..errors.update_browser_stream_error import UpdateBrowserStreamErrorBody, update_browser_stream_error_mapper
from ..errors.update_session_error import UpdateSessionErrorBody, update_session_error_mapper
from ..models.browsers_sessions_invoke_request import BrowsersSessionsInvokeRequest, BrowsersSessionsInvokeRequestDict
from ..models.browsers_sessions_list_request import BrowsersSessionsListRequest, BrowsersSessionsListRequestDict
from ..models.browsers_sessions_start_request import BrowsersSessionsStartRequest, BrowsersSessionsStartRequestDict
from ..models.browsers_sessions_stop_request import BrowsersSessionsStopRequest, BrowsersSessionsStopRequestDict
from ..models.browsers_sessions_streams_update_request import (
    BrowsersSessionsStreamsUpdateRequest,
    BrowsersSessionsStreamsUpdateRequestDict,
)
from ..models.code_interpreters_sessions_list_request import (
    CodeInterpretersSessionsListRequest,
    CodeInterpretersSessionsListRequestDict,
)
from ..models.code_interpreters_sessions_start_request import (
    CodeInterpretersSessionsStartRequest,
    CodeInterpretersSessionsStartRequestDict,
)
from ..models.code_interpreters_sessions_stop_request import (
    CodeInterpretersSessionsStopRequest,
    CodeInterpretersSessionsStopRequestDict,
)
from ..models.create_session_response import CreateSessionResponse
from ..models.delete_capacity_provider_session_response import DeleteCapacityProviderSessionResponse
from ..models.end_session_response import EndSessionResponse
from ..models.get_browser_session_response import GetBrowserSessionResponse
from ..models.get_code_interpreter_session_response import GetCodeInterpreterSessionResponse
from ..models.get_session_response import GetSessionResponse
from ..models.invoke_browser_response import InvokeBrowserResponse
from ..models.list_browser_sessions_response import ListBrowserSessionsResponse
from ..models.list_code_interpreter_sessions_response import ListCodeInterpreterSessionsResponse
from ..models.list_events_output import ListEventsOutput
from ..models.list_sessions_output import ListSessionsOutput
from ..models.list_sessions_response import ListSessionsResponse
from ..models.memories_actor_sessions_request import MemoriesActorSessionsRequest, MemoriesActorSessionsRequestDict
from ..models.memories_actor_sessions_session_id_request import (
    MemoriesActorSessionsSessionIdRequest,
    MemoriesActorSessionsSessionIdRequestDict,
)
from ..models.sessions_request import SessionsRequest, SessionsRequestDict
from ..models.sessions_request_update_session import SessionsRequestUpdateSession, SessionsRequestUpdateSessionDict
from ..models.start_browser_session_response import StartBrowserSessionResponse
from ..models.start_code_interpreter_session_response import StartCodeInterpreterSessionResponse
from ..models.stop_browser_session_response import StopBrowserSessionResponse
from ..models.stop_code_interpreter_session_response import StopCodeInterpreterSessionResponse
from ..models.update_browser_stream_response import UpdateBrowserStreamResponse
from ..models.update_session_response import UpdateSessionResponse
from ..server.server import Server


class Sessions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SessionsWithRawResponse(client, server, auth)

    def create_session(
        self,
        *,
        body: SessionsRequest | SessionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSessionResponse:
        """Creates a session to temporarily store conversations for generative AI (GenAI) applications built with
        open-source frameworks such as LangGraph and LlamaIndex. Sessions enable you to save the state of conversations
        at checkpoints, with the added security and infrastructure of Amazon Web Services. For more information, see
        Store and retrieve conversation history and context with Amazon Bedrock sessions. By default, Amazon Bedrock
        uses Amazon Web Services-managed keys for session encryption, including session metadata, or you can use your
        own KMS key. For more information, see Amazon Bedrock session encryption. You use a session to store state and
        conversation history for generative AI applications built with open-source frameworks. For Amazon Bedrock
        Agents, the service automatically manages conversation context and associates them with the agent-specific
        sessionId you specify in the InvokeAgent API operation. Related APIs: ListSessions GetSession EndSession
        DeleteSession

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException;
                ValidationException ThrottlingException ``error`` is ``ServiceQuotaExceededException |
                AccessDeniedException | ConflictException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_session(body=body, request_options=request_options))

    def delete_capacity_provider_session(
        self, capacity_provider_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteCapacityProviderSessionResponse:
        """Deletes a session associated with a capacity provider in Amazon Bedrock AgentCore and makes the session
        unavailable for further use. To delete a capacity provider session, specify both the capacity provider
        identifier and the session ID. After you delete a session, you cannot restart it.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider associated with the session.
            session_id: The unique identifier of the capacity provider session to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_capacity_provider_session(
                capacity_provider_id, session_id, request_options=request_options
            ),
        )

    def delete_session(
        self, session_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a session that you ended. You can't delete a session with an ACTIVE status. To delete an active
        session, you must first end it with the EndSession API operation. For more information about sessions, see Store
        and retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: The unique identifier for the session to be deleted. You can specify either the
                session's sessionId or its Amazon Resource Name (ARN).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_session(session_identifier, request_options=request_options))

    def end_session(
        self, session_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> EndSessionResponse:
        """Ends the session. After you end a session, you can still access its content but you can’t add to it. To
        delete the session and it's content, you use the DeleteSession API operation. For more information about
        sessions, see Store and retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: The unique identifier for the session to end. You can specify either the session's
                sessionId or its Amazon Resource Name (ARN).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.end_session(session_identifier, request_options=request_options))

    def get_browser_session(
        self, browser_identifier: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetBrowserSessionResponse:
        """Retrieves detailed information about a specific browser session in Amazon Bedrock AgentCore. This operation
        returns the session's configuration, current status, associated streams, and metadata. To get a browser session,
        you must specify both the browser identifier and the session ID. The response includes information about the
        session's viewport configuration, timeout settings, and stream endpoints. The following operations are related
        to GetBrowserSession: StartBrowserSession ListBrowserSessions StopBrowserSession

        Args:
            browser_identifier: The unique identifier of the browser associated with the session.
            session_id: The unique identifier of the browser session to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_browser_session(browser_identifier, session_id, request_options=request_options)
        )

    def get_code_interpreter_session(
        self, code_interpreter_identifier: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetCodeInterpreterSessionResponse:
        """Retrieves detailed information about a specific code interpreter session in Amazon Bedrock AgentCore. This
        operation returns the session's configuration, current status, and metadata. To get a code interpreter session,
        you must specify both the code interpreter identifier and the session ID. The response includes information
        about the session's timeout settings and current status. The following operations are related to
        GetCodeInterpreterSession: StartCodeInterpreterSession ListCodeInterpreterSessions StopCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter associated with the session.
            session_id: The unique identifier of the code interpreter session to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_code_interpreter_session(
                code_interpreter_identifier, session_id, request_options=request_options
            ),
        )

    def get_session(
        self, session_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSessionResponse:
        """Retrieves details about a specific session. For more information about sessions, see Store and retrieve
        conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: A unique identifier for the session to retrieve. You can specify either the session's
                sessionId or its Amazon Resource Name (ARN).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.get_session(session_identifier, request_options=request_options))

    def invoke_browser(
        self,
        browser_identifier: str,
        x_amzn_browser_session_id: str,
        *,
        body: BrowsersSessionsInvokeRequest | BrowsersSessionsInvokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InvokeBrowserResponse:
        """Invokes an operating system-level action on a browser session in Amazon Bedrock AgentCore. This operation
        provides direct OS-level control over browser sessions, enabling mouse actions, keyboard input, and screenshots
        that the WebSocket-based Chrome DevTools Protocol (CDP) cannot handle — such as interacting with print dialogs,
        context menus, and JavaScript alerts. You send a request with exactly one action in the BrowserAction union, and
        receive a corresponding result in the BrowserActionResult union. The following operations are related to
        InvokeBrowser: StartBrowserSession GetBrowserSession StopBrowserSession

        Args:
            browser_identifier: The unique identifier of the browser associated with the session. This must match the
                identifier used when creating the session with StartBrowserSession.
            x_amzn_browser_session_id: The unique identifier of the browser session on which to perform the action. This
                must be an active session created with StartBrowserSession.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.invoke_browser(
                browser_identifier, x_amzn_browser_session_id, body=body, request_options=request_options
            ),
        )

    def list_browser_sessions(
        self,
        browser_identifier: str,
        *,
        body: BrowsersSessionsListRequest | BrowsersSessionsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBrowserSessionsResponse:
        """Retrieves a list of browser sessions in Amazon Bedrock AgentCore that match the specified criteria. This
        operation returns summary information about each session, including identifiers, status, and timestamps. You can
        filter the results by browser identifier and session status. The operation supports pagination to handle large
        result sets efficiently. We recommend using pagination to ensure that the operation returns quickly and
        successfully when retrieving large numbers of sessions. The following operations are related to
        ListBrowserSessions: StartBrowserSession GetBrowserSession

        Args:
            browser_identifier: The unique identifier of the browser to list sessions for. If specified, only sessions
                for this browser are returned. If not specified, sessions for all browsers are returned.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_browser_sessions(
                browser_identifier, body=body, request_options=request_options
            ),
        )

    def list_code_interpreter_sessions(
        self,
        code_interpreter_identifier: str,
        *,
        body: CodeInterpretersSessionsListRequest | CodeInterpretersSessionsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCodeInterpreterSessionsResponse:
        """Retrieves a list of code interpreter sessions in Amazon Bedrock AgentCore that match the specified criteria.
        This operation returns summary information about each session, including identifiers, status, and timestamps.
        You can filter the results by code interpreter identifier and session status. The operation supports pagination
        to handle large result sets efficiently. We recommend using pagination to ensure that the operation returns
        quickly and successfully when retrieving large numbers of sessions. The following operations are related to
        ListCodeInterpreterSessions: StartCodeInterpreterSession GetCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter to list sessions for. If
                specified, only sessions for this code interpreter are returned. If not specified, sessions for all code
                interpreters are returned.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_code_interpreter_sessions(
                code_interpreter_identifier, body=body, request_options=request_options
            ),
        )

    def list_events(
        self,
        memory_id: str,
        session_id: str,
        actor_id: str,
        *,
        body: MemoriesActorSessionsSessionIdRequest | MemoriesActorSessionsSessionIdRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEventsOutput:
        """Lists events in an AgentCore Memory resource based on specified criteria. We recommend using pagination to
        ensure that the operation returns quickly and successfully. To use this operation, you must have the
        bedrock-agentcore:ListEvents permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource for which to list events.
            session_id: The identifier of the session for which to list events.
            actor_id: The identifier of the actor for which to list events.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; ValidationException ResourceNotFoundException
                ServiceException ServiceQuotaExceededException ThrottledException ``error`` is ``InvalidInputException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_events(
                memory_id, session_id, actor_id, body=body, request_options=request_options
            ),
        )

    def list_sessions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSessionsResponse:
        """Lists all sessions in your Amazon Web Services account. For more information about sessions, see Store and
        retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_sessions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_sessions_amazon_bedrock_sessions_api(
        self,
        memory_id: str,
        actor_id: str,
        *,
        body: MemoriesActorSessionsRequest | MemoriesActorSessionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSessionsOutput:
        """Lists sessions in an AgentCore Memory resource based on specified criteria. We recommend using pagination to
        ensure that the operation returns quickly and successfully. Empty sessions are automatically deleted after one
        day. To use this operation, you must have the bedrock-agentcore:ListSessions permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource for which to list sessions.
            actor_id: The identifier of the actor for which to list sessions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; ValidationException ResourceNotFoundException
                ServiceException ServiceQuotaExceededException ThrottledException ``error`` is ``InvalidInputException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_sessions_amazon_bedrock_sessions_api(
                memory_id, actor_id, body=body, request_options=request_options
            ),
        )

    def start_browser_session(
        self,
        browser_identifier: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: BrowsersSessionsStartRequest | BrowsersSessionsStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartBrowserSessionResponse:
        """Creates and initializes a browser session in Amazon Bedrock AgentCore. The session enables agents to navigate
        and interact with web content, extract information from websites, and perform web-based tasks as part of their
        response generation. To create a session, you must specify a browser identifier and a name. You can also
        configure the viewport dimensions to control the visible area of web content. The session remains active until
        it times out or you explicitly stop it using the StopBrowserSession operation. The following operations are
        related to StartBrowserSession: GetBrowserSession UpdateBrowserStream SaveBrowserSessionProfile
        StopBrowserSession InvokeBrowser

        Args:
            browser_identifier: The unique identifier of the browser to use for this session. This identifier specifies
                which browser environment to initialize for the session.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.start_browser_session(
                browser_identifier,
                x_amzn_trace_id=x_amzn_trace_id,
                traceparent=traceparent,
                body=body,
                request_options=request_options,
            ),
        )

    def start_code_interpreter_session(
        self,
        code_interpreter_identifier: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: CodeInterpretersSessionsStartRequest | CodeInterpretersSessionsStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartCodeInterpreterSessionResponse:
        """Creates and initializes a code interpreter session in Amazon Bedrock AgentCore. The session enables agents to
        execute code as part of their response generation, supporting programming languages such as Python for data
        analysis, visualization, and computation tasks. To create a session, you must specify a code interpreter
        identifier and a name. The session remains active until it times out or you explicitly stop it using the
        StopCodeInterpreterSession operation. The following operations are related to StartCodeInterpreterSession:
        InvokeCodeInterpreter GetCodeInterpreterSession StopCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter to use for this session. This
                identifier specifies which code interpreter environment to initialize for the session.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.start_code_interpreter_session(
                code_interpreter_identifier,
                x_amzn_trace_id=x_amzn_trace_id,
                traceparent=traceparent,
                body=body,
                request_options=request_options,
            ),
        )

    def stop_browser_session(
        self,
        browser_identifier: str,
        session_id: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: BrowsersSessionsStopRequest | BrowsersSessionsStopRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StopBrowserSessionResponse:
        """Terminates an active browser session in Amazon Bedrock AgentCore. This operation stops the session, releases
        associated resources, and makes the session unavailable for further use. To stop a browser session, you must
        specify both the browser identifier and the session ID. Once stopped, a session cannot be restarted; you must
        create a new session using StartBrowserSession. The following operations are related to StopBrowserSession:
        StartBrowserSession GetBrowserSession

        Args:
            browser_identifier: The unique identifier of the browser associated with the session.
            session_id: The unique identifier of the browser session to stop.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.stop_browser_session(
                browser_identifier,
                session_id,
                x_amzn_trace_id=x_amzn_trace_id,
                traceparent=traceparent,
                body=body,
                request_options=request_options,
            ),
        )

    def stop_code_interpreter_session(
        self,
        code_interpreter_identifier: str,
        session_id: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: CodeInterpretersSessionsStopRequest | CodeInterpretersSessionsStopRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StopCodeInterpreterSessionResponse:
        """Terminates an active code interpreter session in Amazon Bedrock AgentCore. This operation stops the session,
        releases associated resources, and makes the session unavailable for further use. To stop a code interpreter
        session, you must specify both the code interpreter identifier and the session ID. Once stopped, a session
        cannot be restarted; you must create a new session using StartCodeInterpreterSession. The following operations
        are related to StopCodeInterpreterSession: StartCodeInterpreterSession GetCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter associated with the session.
            session_id: The unique identifier of the code interpreter session to stop.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.stop_code_interpreter_session(
                code_interpreter_identifier,
                session_id,
                x_amzn_trace_id=x_amzn_trace_id,
                traceparent=traceparent,
                body=body,
                request_options=request_options,
            ),
        )

    def update_browser_stream(
        self,
        browser_identifier: str,
        session_id: str,
        *,
        body: BrowsersSessionsStreamsUpdateRequest | BrowsersSessionsStreamsUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateBrowserStreamResponse:
        """Updates a browser stream. To use this operation, you must have permissions to perform the
        bedrock:UpdateBrowserStream action.

        Args:
            browser_identifier: The identifier of the browser.
            session_id: The identifier of the browser session.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_browser_stream(
                browser_identifier, session_id, body=body, request_options=request_options
            ),
        )

    def update_session(
        self,
        session_identifier: str,
        *,
        body: SessionsRequestUpdateSession | SessionsRequestUpdateSessionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateSessionResponse:
        """Updates the metadata or encryption settings of a session. For more information about sessions, see Store and
        retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: The unique identifier of the session to modify. You can specify either the session's
                sessionId or its Amazon Resource Name (ARN).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_session(session_identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> SessionsWithRawResponse:
        return self._with_raw_response


class AsyncSessions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSessionsWithRawResponse(client, server, auth)

    async def create_session(
        self,
        *,
        body: SessionsRequest | SessionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSessionResponse:
        """Creates a session to temporarily store conversations for generative AI (GenAI) applications built with
        open-source frameworks such as LangGraph and LlamaIndex. Sessions enable you to save the state of conversations
        at checkpoints, with the added security and infrastructure of Amazon Web Services. For more information, see
        Store and retrieve conversation history and context with Amazon Bedrock sessions. By default, Amazon Bedrock
        uses Amazon Web Services-managed keys for session encryption, including session metadata, or you can use your
        own KMS key. For more information, see Amazon Bedrock session encryption. You use a session to store state and
        conversation history for generative AI applications built with open-source frameworks. For Amazon Bedrock
        Agents, the service automatically manages conversation context and associates them with the agent-specific
        sessionId you specify in the InvokeAgent API operation. Related APIs: ListSessions GetSession EndSession
        DeleteSession

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException;
                ValidationException ThrottlingException ``error`` is ``ServiceQuotaExceededException |
                AccessDeniedException | ConflictException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_session(body=body, request_options=request_options))

    async def delete_capacity_provider_session(
        self, capacity_provider_id: str, session_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteCapacityProviderSessionResponse:
        """Deletes a session associated with a capacity provider in Amazon Bedrock AgentCore and makes the session
        unavailable for further use. To delete a capacity provider session, specify both the capacity provider
        identifier and the session ID. After you delete a session, you cannot restart it.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider associated with the session.
            session_id: The unique identifier of the capacity provider session to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_capacity_provider_session(
                capacity_provider_id, session_id, request_options=request_options
            ),
        )

    async def delete_session(
        self, session_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a session that you ended. You can't delete a session with an ACTIVE status. To delete an active
        session, you must first end it with the EndSession API operation. For more information about sessions, see Store
        and retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: The unique identifier for the session to be deleted. You can specify either the
                session's sessionId or its Amazon Resource Name (ARN).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_session(session_identifier, request_options=request_options))

    async def end_session(
        self, session_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EndSessionResponse:
        """Ends the session. After you end a session, you can still access its content but you can’t add to it. To
        delete the session and it's content, you use the DeleteSession API operation. For more information about
        sessions, see Store and retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: The unique identifier for the session to end. You can specify either the session's
                sessionId or its Amazon Resource Name (ARN).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.end_session(session_identifier, request_options=request_options))

    async def get_browser_session(
        self, browser_identifier: str, session_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetBrowserSessionResponse:
        """Retrieves detailed information about a specific browser session in Amazon Bedrock AgentCore. This operation
        returns the session's configuration, current status, associated streams, and metadata. To get a browser session,
        you must specify both the browser identifier and the session ID. The response includes information about the
        session's viewport configuration, timeout settings, and stream endpoints. The following operations are related
        to GetBrowserSession: StartBrowserSession ListBrowserSessions StopBrowserSession

        Args:
            browser_identifier: The unique identifier of the browser associated with the session.
            session_id: The unique identifier of the browser session to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_browser_session(
                browser_identifier, session_id, request_options=request_options
            ),
        )

    async def get_code_interpreter_session(
        self,
        code_interpreter_identifier: str,
        session_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCodeInterpreterSessionResponse:
        """Retrieves detailed information about a specific code interpreter session in Amazon Bedrock AgentCore. This
        operation returns the session's configuration, current status, and metadata. To get a code interpreter session,
        you must specify both the code interpreter identifier and the session ID. The response includes information
        about the session's timeout settings and current status. The following operations are related to
        GetCodeInterpreterSession: StartCodeInterpreterSession ListCodeInterpreterSessions StopCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter associated with the session.
            session_id: The unique identifier of the code interpreter session to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_code_interpreter_session(
                code_interpreter_identifier, session_id, request_options=request_options
            ),
        )

    async def get_session(
        self, session_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSessionResponse:
        """Retrieves details about a specific session. For more information about sessions, see Store and retrieve
        conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: A unique identifier for the session to retrieve. You can specify either the session's
                sessionId or its Amazon Resource Name (ARN).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_session(session_identifier, request_options=request_options))

    async def invoke_browser(
        self,
        browser_identifier: str,
        x_amzn_browser_session_id: str,
        *,
        body: BrowsersSessionsInvokeRequest | BrowsersSessionsInvokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InvokeBrowserResponse:
        """Invokes an operating system-level action on a browser session in Amazon Bedrock AgentCore. This operation
        provides direct OS-level control over browser sessions, enabling mouse actions, keyboard input, and screenshots
        that the WebSocket-based Chrome DevTools Protocol (CDP) cannot handle — such as interacting with print dialogs,
        context menus, and JavaScript alerts. You send a request with exactly one action in the BrowserAction union, and
        receive a corresponding result in the BrowserActionResult union. The following operations are related to
        InvokeBrowser: StartBrowserSession GetBrowserSession StopBrowserSession

        Args:
            browser_identifier: The unique identifier of the browser associated with the session. This must match the
                identifier used when creating the session with StartBrowserSession.
            x_amzn_browser_session_id: The unique identifier of the browser session on which to perform the action. This
                must be an active session created with StartBrowserSession.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.invoke_browser(
                browser_identifier, x_amzn_browser_session_id, body=body, request_options=request_options
            ),
        )

    async def list_browser_sessions(
        self,
        browser_identifier: str,
        *,
        body: BrowsersSessionsListRequest | BrowsersSessionsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBrowserSessionsResponse:
        """Retrieves a list of browser sessions in Amazon Bedrock AgentCore that match the specified criteria. This
        operation returns summary information about each session, including identifiers, status, and timestamps. You can
        filter the results by browser identifier and session status. The operation supports pagination to handle large
        result sets efficiently. We recommend using pagination to ensure that the operation returns quickly and
        successfully when retrieving large numbers of sessions. The following operations are related to
        ListBrowserSessions: StartBrowserSession GetBrowserSession

        Args:
            browser_identifier: The unique identifier of the browser to list sessions for. If specified, only sessions
                for this browser are returned. If not specified, sessions for all browsers are returned.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_browser_sessions(
                browser_identifier, body=body, request_options=request_options
            ),
        )

    async def list_code_interpreter_sessions(
        self,
        code_interpreter_identifier: str,
        *,
        body: CodeInterpretersSessionsListRequest | CodeInterpretersSessionsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCodeInterpreterSessionsResponse:
        """Retrieves a list of code interpreter sessions in Amazon Bedrock AgentCore that match the specified criteria.
        This operation returns summary information about each session, including identifiers, status, and timestamps.
        You can filter the results by code interpreter identifier and session status. The operation supports pagination
        to handle large result sets efficiently. We recommend using pagination to ensure that the operation returns
        quickly and successfully when retrieving large numbers of sessions. The following operations are related to
        ListCodeInterpreterSessions: StartCodeInterpreterSession GetCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter to list sessions for. If
                specified, only sessions for this code interpreter are returned. If not specified, sessions for all code
                interpreters are returned.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_code_interpreter_sessions(
                code_interpreter_identifier, body=body, request_options=request_options
            ),
        )

    async def list_events(
        self,
        memory_id: str,
        session_id: str,
        actor_id: str,
        *,
        body: MemoriesActorSessionsSessionIdRequest | MemoriesActorSessionsSessionIdRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEventsOutput:
        """Lists events in an AgentCore Memory resource based on specified criteria. We recommend using pagination to
        ensure that the operation returns quickly and successfully. To use this operation, you must have the
        bedrock-agentcore:ListEvents permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource for which to list events.
            session_id: The identifier of the session for which to list events.
            actor_id: The identifier of the actor for which to list events.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; ValidationException ResourceNotFoundException
                ServiceException ServiceQuotaExceededException ThrottledException ``error`` is ``InvalidInputException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_events(
                memory_id, session_id, actor_id, body=body, request_options=request_options
            ),
        )

    async def list_sessions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSessionsResponse:
        """Lists all sessions in your Amazon Web Services account. For more information about sessions, see Store and
        retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_sessions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_sessions_amazon_bedrock_sessions_api(
        self,
        memory_id: str,
        actor_id: str,
        *,
        body: MemoriesActorSessionsRequest | MemoriesActorSessionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSessionsOutput:
        """Lists sessions in an AgentCore Memory resource based on specified criteria. We recommend using pagination to
        ensure that the operation returns quickly and successfully. Empty sessions are automatically deleted after one
        day. To use this operation, you must have the bedrock-agentcore:ListSessions permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource for which to list sessions.
            actor_id: The identifier of the actor for which to list sessions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; ValidationException ResourceNotFoundException
                ServiceException ServiceQuotaExceededException ThrottledException ``error`` is ``InvalidInputException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_sessions_amazon_bedrock_sessions_api(
                memory_id, actor_id, body=body, request_options=request_options
            ),
        )

    async def start_browser_session(
        self,
        browser_identifier: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: BrowsersSessionsStartRequest | BrowsersSessionsStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartBrowserSessionResponse:
        """Creates and initializes a browser session in Amazon Bedrock AgentCore. The session enables agents to navigate
        and interact with web content, extract information from websites, and perform web-based tasks as part of their
        response generation. To create a session, you must specify a browser identifier and a name. You can also
        configure the viewport dimensions to control the visible area of web content. The session remains active until
        it times out or you explicitly stop it using the StopBrowserSession operation. The following operations are
        related to StartBrowserSession: GetBrowserSession UpdateBrowserStream SaveBrowserSessionProfile
        StopBrowserSession InvokeBrowser

        Args:
            browser_identifier: The unique identifier of the browser to use for this session. This identifier specifies
                which browser environment to initialize for the session.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.start_browser_session(
                browser_identifier,
                x_amzn_trace_id=x_amzn_trace_id,
                traceparent=traceparent,
                body=body,
                request_options=request_options,
            ),
        )

    async def start_code_interpreter_session(
        self,
        code_interpreter_identifier: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: CodeInterpretersSessionsStartRequest | CodeInterpretersSessionsStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartCodeInterpreterSessionResponse:
        """Creates and initializes a code interpreter session in Amazon Bedrock AgentCore. The session enables agents to
        execute code as part of their response generation, supporting programming languages such as Python for data
        analysis, visualization, and computation tasks. To create a session, you must specify a code interpreter
        identifier and a name. The session remains active until it times out or you explicitly stop it using the
        StopCodeInterpreterSession operation. The following operations are related to StartCodeInterpreterSession:
        InvokeCodeInterpreter GetCodeInterpreterSession StopCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter to use for this session. This
                identifier specifies which code interpreter environment to initialize for the session.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.start_code_interpreter_session(
                code_interpreter_identifier,
                x_amzn_trace_id=x_amzn_trace_id,
                traceparent=traceparent,
                body=body,
                request_options=request_options,
            ),
        )

    async def stop_browser_session(
        self,
        browser_identifier: str,
        session_id: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: BrowsersSessionsStopRequest | BrowsersSessionsStopRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StopBrowserSessionResponse:
        """Terminates an active browser session in Amazon Bedrock AgentCore. This operation stops the session, releases
        associated resources, and makes the session unavailable for further use. To stop a browser session, you must
        specify both the browser identifier and the session ID. Once stopped, a session cannot be restarted; you must
        create a new session using StartBrowserSession. The following operations are related to StopBrowserSession:
        StartBrowserSession GetBrowserSession

        Args:
            browser_identifier: The unique identifier of the browser associated with the session.
            session_id: The unique identifier of the browser session to stop.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.stop_browser_session(
                browser_identifier,
                session_id,
                x_amzn_trace_id=x_amzn_trace_id,
                traceparent=traceparent,
                body=body,
                request_options=request_options,
            ),
        )

    async def stop_code_interpreter_session(
        self,
        code_interpreter_identifier: str,
        session_id: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: CodeInterpretersSessionsStopRequest | CodeInterpretersSessionsStopRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StopCodeInterpreterSessionResponse:
        """Terminates an active code interpreter session in Amazon Bedrock AgentCore. This operation stops the session,
        releases associated resources, and makes the session unavailable for further use. To stop a code interpreter
        session, you must specify both the code interpreter identifier and the session ID. Once stopped, a session
        cannot be restarted; you must create a new session using StartCodeInterpreterSession. The following operations
        are related to StopCodeInterpreterSession: StartCodeInterpreterSession GetCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter associated with the session.
            session_id: The unique identifier of the code interpreter session to stop.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.stop_code_interpreter_session(
                code_interpreter_identifier,
                session_id,
                x_amzn_trace_id=x_amzn_trace_id,
                traceparent=traceparent,
                body=body,
                request_options=request_options,
            ),
        )

    async def update_browser_stream(
        self,
        browser_identifier: str,
        session_id: str,
        *,
        body: BrowsersSessionsStreamsUpdateRequest | BrowsersSessionsStreamsUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateBrowserStreamResponse:
        """Updates a browser stream. To use this operation, you must have permissions to perform the
        bedrock:UpdateBrowserStream action.

        Args:
            browser_identifier: The identifier of the browser.
            session_id: The identifier of the browser session.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_browser_stream(
                browser_identifier, session_id, body=body, request_options=request_options
            ),
        )

    async def update_session(
        self,
        session_identifier: str,
        *,
        body: SessionsRequestUpdateSession | SessionsRequestUpdateSessionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateSessionResponse:
        """Updates the metadata or encryption settings of a session. For more information about sessions, see Store and
        retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: The unique identifier of the session to modify. You can specify either the session's
                sessionId or its Amazon Resource Name (ARN).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_session(session_identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSessionsWithRawResponse:
        return self._with_raw_response


class SessionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_session(
        self,
        *,
        body: SessionsRequest | SessionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSessionResponse, CreateSessionErrorBody]:
        """Creates a session to temporarily store conversations for generative AI (GenAI) applications built with
        open-source frameworks such as LangGraph and LlamaIndex. Sessions enable you to save the state of conversations
        at checkpoints, with the added security and infrastructure of Amazon Web Services. For more information, see
        Store and retrieve conversation history and context with Amazon Bedrock sessions. By default, Amazon Bedrock
        uses Amazon Web Services-managed keys for session encryption, including session metadata, or you can use your
        own KMS key. For more information, see Amazon Bedrock session encryption. You use a session to store state and
        conversation history for generative AI applications built with open-source frameworks. For Amazon Bedrock
        Agents, the service automatically manages conversation context and associates them with the agent-specific
        sessionId you specify in the InvokeAgent API operation. Related APIs: ListSessions GetSession EndSession
        DeleteSession

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/sessions/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SessionsRequest | SessionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSessionResponse],
            error_mapper=create_session_error_mapper,
            request_options=request_options,
        )

    def delete_capacity_provider_session(
        self, capacity_provider_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteCapacityProviderSessionResponse, DeleteCapacityProviderSessionErrorBody]:
        """Deletes a session associated with a capacity provider in Amazon Bedrock AgentCore and makes the session
        unavailable for further use. To delete a capacity provider session, specify both the capacity provider
        identifier and the session ID. After you delete a session, you cannot restart it.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider associated with the session.
            session_id: The unique identifier of the capacity provider session to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/capacity-providers/{capacityProviderId}/sessions/{sessionId}"),
            path_params=[param[str]("capacityProviderId", capacity_provider_id), param[str]("sessionId", session_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteCapacityProviderSessionResponse],
            error_mapper=delete_capacity_provider_session_error_mapper,
            request_options=request_options,
        )

    def delete_session(
        self, session_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteSessionErrorBody]:
        """Deletes a session that you ended. You can't delete a session with an ACTIVE status. To delete an active
        session, you must first end it with the EndSession API operation. For more information about sessions, see Store
        and retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: The unique identifier for the session to be deleted. You can specify either the
                session's sessionId or its Amazon Resource Name (ARN).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}/"),
            path_params=[param[str]("sessionIdentifier", session_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_session_error_mapper,
            request_options=request_options,
        )

    def end_session(
        self, session_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EndSessionResponse, EndSessionErrorBody]:
        """Ends the session. After you end a session, you can still access its content but you can’t add to it. To
        delete the session and it's content, you use the DeleteSession API operation. For more information about
        sessions, see Store and retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: The unique identifier for the session to end. You can specify either the session's
                sessionId or its Amazon Resource Name (ARN).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}"),
            path_params=[param[str]("sessionIdentifier", session_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EndSessionResponse],
            error_mapper=end_session_error_mapper,
            request_options=request_options,
        )

    def get_browser_session(
        self, browser_identifier: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetBrowserSessionResponse, GetBrowserSessionErrorBody]:
        """Retrieves detailed information about a specific browser session in Amazon Bedrock AgentCore. This operation
        returns the session's configuration, current status, associated streams, and metadata. To get a browser session,
        you must specify both the browser identifier and the session ID. The response includes information about the
        session's viewport configuration, timeout settings, and stream endpoints. The following operations are related
        to GetBrowserSession: StartBrowserSession ListBrowserSessions StopBrowserSession

        Args:
            browser_identifier: The unique identifier of the browser associated with the session.
            session_id: The unique identifier of the browser session to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/browsers/{browserIdentifier}/sessions/get"),
            path_params=[param[str]("browserIdentifier", browser_identifier)],
            query_params=[param[str]("sessionId", session_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBrowserSessionResponse],
            error_mapper=get_browser_session_error_mapper,
            request_options=request_options,
        )

    def get_code_interpreter_session(
        self, code_interpreter_identifier: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCodeInterpreterSessionResponse, GetCodeInterpreterSessionErrorBody]:
        """Retrieves detailed information about a specific code interpreter session in Amazon Bedrock AgentCore. This
        operation returns the session's configuration, current status, and metadata. To get a code interpreter session,
        you must specify both the code interpreter identifier and the session ID. The response includes information
        about the session's timeout settings and current status. The following operations are related to
        GetCodeInterpreterSession: StartCodeInterpreterSession ListCodeInterpreterSessions StopCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter associated with the session.
            session_id: The unique identifier of the code interpreter session to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/code-interpreters/{codeInterpreterIdentifier}/sessions/get"),
            path_params=[param[str]("codeInterpreterIdentifier", code_interpreter_identifier)],
            query_params=[param[str]("sessionId", session_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCodeInterpreterSessionResponse],
            error_mapper=get_code_interpreter_session_error_mapper,
            request_options=request_options,
        )

    def get_session(
        self, session_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSessionResponse, GetSessionErrorBody]:
        """Retrieves details about a specific session. For more information about sessions, see Store and retrieve
        conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: A unique identifier for the session to retrieve. You can specify either the session's
                sessionId or its Amazon Resource Name (ARN).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}/"),
            path_params=[param[str]("sessionIdentifier", session_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSessionResponse],
            error_mapper=get_session_error_mapper,
            request_options=request_options,
        )

    def invoke_browser(
        self,
        browser_identifier: str,
        x_amzn_browser_session_id: str,
        *,
        body: BrowsersSessionsInvokeRequest | BrowsersSessionsInvokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeBrowserResponse, InvokeBrowserErrorBody]:
        """Invokes an operating system-level action on a browser session in Amazon Bedrock AgentCore. This operation
        provides direct OS-level control over browser sessions, enabling mouse actions, keyboard input, and screenshots
        that the WebSocket-based Chrome DevTools Protocol (CDP) cannot handle — such as interacting with print dialogs,
        context menus, and JavaScript alerts. You send a request with exactly one action in the BrowserAction union, and
        receive a corresponding result in the BrowserActionResult union. The following operations are related to
        InvokeBrowser: StartBrowserSession GetBrowserSession StopBrowserSession

        Args:
            browser_identifier: The unique identifier of the browser associated with the session. This must match the
                identifier used when creating the session with StartBrowserSession.
            x_amzn_browser_session_id: The unique identifier of the browser session on which to perform the action. This
                must be an active session created with StartBrowserSession.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/browsers/{browserIdentifier}/sessions/invoke"),
            path_params=[param[str]("browserIdentifier", browser_identifier)],
            headers=[
                param[str]("x-amzn-browser-session-id", x_amzn_browser_session_id),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[BrowsersSessionsInvokeRequest | BrowsersSessionsInvokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InvokeBrowserResponse],
            error_mapper=invoke_browser_error_mapper,
            request_options=request_options,
        )

    def list_browser_sessions(
        self,
        browser_identifier: str,
        *,
        body: BrowsersSessionsListRequest | BrowsersSessionsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBrowserSessionsResponse, ListBrowserSessionsErrorBody]:
        """Retrieves a list of browser sessions in Amazon Bedrock AgentCore that match the specified criteria. This
        operation returns summary information about each session, including identifiers, status, and timestamps. You can
        filter the results by browser identifier and session status. The operation supports pagination to handle large
        result sets efficiently. We recommend using pagination to ensure that the operation returns quickly and
        successfully when retrieving large numbers of sessions. The following operations are related to
        ListBrowserSessions: StartBrowserSession GetBrowserSession

        Args:
            browser_identifier: The unique identifier of the browser to list sessions for. If specified, only sessions
                for this browser are returned. If not specified, sessions for all browsers are returned.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/browsers/{browserIdentifier}/sessions/list"),
            path_params=[param[str]("browserIdentifier", browser_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BrowsersSessionsListRequest | BrowsersSessionsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBrowserSessionsResponse],
            error_mapper=list_browser_sessions_error_mapper,
            request_options=request_options,
        )

    def list_code_interpreter_sessions(
        self,
        code_interpreter_identifier: str,
        *,
        body: CodeInterpretersSessionsListRequest | CodeInterpretersSessionsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCodeInterpreterSessionsResponse, ListCodeInterpreterSessionsErrorBody]:
        """Retrieves a list of code interpreter sessions in Amazon Bedrock AgentCore that match the specified criteria.
        This operation returns summary information about each session, including identifiers, status, and timestamps.
        You can filter the results by code interpreter identifier and session status. The operation supports pagination
        to handle large result sets efficiently. We recommend using pagination to ensure that the operation returns
        quickly and successfully when retrieving large numbers of sessions. The following operations are related to
        ListCodeInterpreterSessions: StartCodeInterpreterSession GetCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter to list sessions for. If
                specified, only sessions for this code interpreter are returned. If not specified, sessions for all code
                interpreters are returned.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/code-interpreters/{codeInterpreterIdentifier}/sessions/list"),
            path_params=[param[str]("codeInterpreterIdentifier", code_interpreter_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodeInterpretersSessionsListRequest | CodeInterpretersSessionsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCodeInterpreterSessionsResponse],
            error_mapper=list_code_interpreter_sessions_error_mapper,
            request_options=request_options,
        )

    def list_events(
        self,
        memory_id: str,
        session_id: str,
        actor_id: str,
        *,
        body: MemoriesActorSessionsSessionIdRequest | MemoriesActorSessionsSessionIdRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEventsOutput, ListEventsErrorBody]:
        """Lists events in an AgentCore Memory resource based on specified criteria. We recommend using pagination to
        ensure that the operation returns quickly and successfully. To use this operation, you must have the
        bedrock-agentcore:ListEvents permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource for which to list events.
            session_id: The identifier of the session for which to list events.
            actor_id: The identifier of the actor for which to list events.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/actor/{actorId}/sessions/{sessionId}"),
            path_params=[
                param[str]("memoryId", memory_id),
                param[str]("sessionId", session_id),
                param[str]("actorId", actor_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesActorSessionsSessionIdRequest | MemoriesActorSessionsSessionIdRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEventsOutput],
            error_mapper=list_events_error_mapper,
            request_options=request_options,
        )

    def list_sessions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSessionsResponse, ListSessionsErrorBody]:
        """Lists all sessions in your Amazon Web Services account. For more information about sessions, see Store and
        retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/sessions/"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSessionsResponse],
            error_mapper=list_sessions_error_mapper,
            request_options=request_options,
        )

    def list_sessions_amazon_bedrock_sessions_api(
        self,
        memory_id: str,
        actor_id: str,
        *,
        body: MemoriesActorSessionsRequest | MemoriesActorSessionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSessionsOutput, ListSessionsAmazonBedrockSessionsApiErrorBody]:
        """Lists sessions in an AgentCore Memory resource based on specified criteria. We recommend using pagination to
        ensure that the operation returns quickly and successfully. Empty sessions are automatically deleted after one
        day. To use this operation, you must have the bedrock-agentcore:ListSessions permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource for which to list sessions.
            actor_id: The identifier of the actor for which to list sessions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/actor/{actorId}/sessions"),
            path_params=[param[str]("memoryId", memory_id), param[str]("actorId", actor_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesActorSessionsRequest | MemoriesActorSessionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSessionsOutput],
            error_mapper=list_sessions_amazon_bedrock_sessions_api_error_mapper,
            request_options=request_options,
        )

    def start_browser_session(
        self,
        browser_identifier: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: BrowsersSessionsStartRequest | BrowsersSessionsStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartBrowserSessionResponse, StartBrowserSessionErrorBody]:
        """Creates and initializes a browser session in Amazon Bedrock AgentCore. The session enables agents to navigate
        and interact with web content, extract information from websites, and perform web-based tasks as part of their
        response generation. To create a session, you must specify a browser identifier and a name. You can also
        configure the viewport dimensions to control the visible area of web content. The session remains active until
        it times out or you explicitly stop it using the StopBrowserSession operation. The following operations are
        related to StartBrowserSession: GetBrowserSession UpdateBrowserStream SaveBrowserSessionProfile
        StopBrowserSession InvokeBrowser

        Args:
            browser_identifier: The unique identifier of the browser to use for this session. This identifier specifies
                which browser environment to initialize for the session.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/browsers/{browserIdentifier}/sessions/start"),
            path_params=[param[str]("browserIdentifier", browser_identifier)],
            headers=[
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("traceparent", traceparent),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[BrowsersSessionsStartRequest | BrowsersSessionsStartRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartBrowserSessionResponse],
            error_mapper=start_browser_session_error_mapper,
            request_options=request_options,
        )

    def start_code_interpreter_session(
        self,
        code_interpreter_identifier: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: CodeInterpretersSessionsStartRequest | CodeInterpretersSessionsStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartCodeInterpreterSessionResponse, StartCodeInterpreterSessionErrorBody]:
        """Creates and initializes a code interpreter session in Amazon Bedrock AgentCore. The session enables agents to
        execute code as part of their response generation, supporting programming languages such as Python for data
        analysis, visualization, and computation tasks. To create a session, you must specify a code interpreter
        identifier and a name. The session remains active until it times out or you explicitly stop it using the
        StopCodeInterpreterSession operation. The following operations are related to StartCodeInterpreterSession:
        InvokeCodeInterpreter GetCodeInterpreterSession StopCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter to use for this session. This
                identifier specifies which code interpreter environment to initialize for the session.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/code-interpreters/{codeInterpreterIdentifier}/sessions/start"),
            path_params=[param[str]("codeInterpreterIdentifier", code_interpreter_identifier)],
            headers=[
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("traceparent", traceparent),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CodeInterpretersSessionsStartRequest | CodeInterpretersSessionsStartRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartCodeInterpreterSessionResponse],
            error_mapper=start_code_interpreter_session_error_mapper,
            request_options=request_options,
        )

    def stop_browser_session(
        self,
        browser_identifier: str,
        session_id: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: BrowsersSessionsStopRequest | BrowsersSessionsStopRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StopBrowserSessionResponse, StopBrowserSessionErrorBody]:
        """Terminates an active browser session in Amazon Bedrock AgentCore. This operation stops the session, releases
        associated resources, and makes the session unavailable for further use. To stop a browser session, you must
        specify both the browser identifier and the session ID. Once stopped, a session cannot be restarted; you must
        create a new session using StartBrowserSession. The following operations are related to StopBrowserSession:
        StartBrowserSession GetBrowserSession

        Args:
            browser_identifier: The unique identifier of the browser associated with the session.
            session_id: The unique identifier of the browser session to stop.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/browsers/{browserIdentifier}/sessions/stop"),
            path_params=[param[str]("browserIdentifier", browser_identifier)],
            query_params=[param[str]("sessionId", session_id)],
            headers=[
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("traceparent", traceparent),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[BrowsersSessionsStopRequest | BrowsersSessionsStopRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopBrowserSessionResponse],
            error_mapper=stop_browser_session_error_mapper,
            request_options=request_options,
        )

    def stop_code_interpreter_session(
        self,
        code_interpreter_identifier: str,
        session_id: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: CodeInterpretersSessionsStopRequest | CodeInterpretersSessionsStopRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StopCodeInterpreterSessionResponse, StopCodeInterpreterSessionErrorBody]:
        """Terminates an active code interpreter session in Amazon Bedrock AgentCore. This operation stops the session,
        releases associated resources, and makes the session unavailable for further use. To stop a code interpreter
        session, you must specify both the code interpreter identifier and the session ID. Once stopped, a session
        cannot be restarted; you must create a new session using StartCodeInterpreterSession. The following operations
        are related to StopCodeInterpreterSession: StartCodeInterpreterSession GetCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter associated with the session.
            session_id: The unique identifier of the code interpreter session to stop.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/code-interpreters/{codeInterpreterIdentifier}/sessions/stop"),
            path_params=[param[str]("codeInterpreterIdentifier", code_interpreter_identifier)],
            query_params=[param[str]("sessionId", session_id)],
            headers=[
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("traceparent", traceparent),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CodeInterpretersSessionsStopRequest | CodeInterpretersSessionsStopRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopCodeInterpreterSessionResponse],
            error_mapper=stop_code_interpreter_session_error_mapper,
            request_options=request_options,
        )

    def update_browser_stream(
        self,
        browser_identifier: str,
        session_id: str,
        *,
        body: BrowsersSessionsStreamsUpdateRequest | BrowsersSessionsStreamsUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateBrowserStreamResponse, UpdateBrowserStreamErrorBody]:
        """Updates a browser stream. To use this operation, you must have permissions to perform the
        bedrock:UpdateBrowserStream action.

        Args:
            browser_identifier: The identifier of the browser.
            session_id: The identifier of the browser session.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/browsers/{browserIdentifier}/sessions/streams/update"),
            path_params=[param[str]("browserIdentifier", browser_identifier)],
            query_params=[param[str]("sessionId", session_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BrowsersSessionsStreamsUpdateRequest | BrowsersSessionsStreamsUpdateRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateBrowserStreamResponse],
            error_mapper=update_browser_stream_error_mapper,
            request_options=request_options,
        )

    def update_session(
        self,
        session_identifier: str,
        *,
        body: SessionsRequestUpdateSession | SessionsRequestUpdateSessionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSessionResponse, UpdateSessionErrorBody]:
        """Updates the metadata or encryption settings of a session. For more information about sessions, see Store and
        retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: The unique identifier of the session to modify. You can specify either the session's
                sessionId or its Amazon Resource Name (ARN).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}/"),
            path_params=[param[str]("sessionIdentifier", session_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SessionsRequestUpdateSession | SessionsRequestUpdateSessionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateSessionResponse],
            error_mapper=update_session_error_mapper,
            request_options=request_options,
        )


class AsyncSessionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_session(
        self,
        *,
        body: SessionsRequest | SessionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSessionResponse, CreateSessionErrorBody]:
        """Creates a session to temporarily store conversations for generative AI (GenAI) applications built with
        open-source frameworks such as LangGraph and LlamaIndex. Sessions enable you to save the state of conversations
        at checkpoints, with the added security and infrastructure of Amazon Web Services. For more information, see
        Store and retrieve conversation history and context with Amazon Bedrock sessions. By default, Amazon Bedrock
        uses Amazon Web Services-managed keys for session encryption, including session metadata, or you can use your
        own KMS key. For more information, see Amazon Bedrock session encryption. You use a session to store state and
        conversation history for generative AI applications built with open-source frameworks. For Amazon Bedrock
        Agents, the service automatically manages conversation context and associates them with the agent-specific
        sessionId you specify in the InvokeAgent API operation. Related APIs: ListSessions GetSession EndSession
        DeleteSession

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/sessions/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SessionsRequest | SessionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSessionResponse],
            error_mapper=create_session_error_mapper,
            request_options=request_options,
        )

    async def delete_capacity_provider_session(
        self, capacity_provider_id: str, session_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteCapacityProviderSessionResponse, DeleteCapacityProviderSessionErrorBody]:
        """Deletes a session associated with a capacity provider in Amazon Bedrock AgentCore and makes the session
        unavailable for further use. To delete a capacity provider session, specify both the capacity provider
        identifier and the session ID. After you delete a session, you cannot restart it.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider associated with the session.
            session_id: The unique identifier of the capacity provider session to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/capacity-providers/{capacityProviderId}/sessions/{sessionId}"),
            path_params=[param[str]("capacityProviderId", capacity_provider_id), param[str]("sessionId", session_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteCapacityProviderSessionResponse],
            error_mapper=delete_capacity_provider_session_error_mapper,
            request_options=request_options,
        )

    async def delete_session(
        self, session_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteSessionErrorBody]:
        """Deletes a session that you ended. You can't delete a session with an ACTIVE status. To delete an active
        session, you must first end it with the EndSession API operation. For more information about sessions, see Store
        and retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: The unique identifier for the session to be deleted. You can specify either the
                session's sessionId or its Amazon Resource Name (ARN).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}/"),
            path_params=[param[str]("sessionIdentifier", session_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_session_error_mapper,
            request_options=request_options,
        )

    async def end_session(
        self, session_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EndSessionResponse, EndSessionErrorBody]:
        """Ends the session. After you end a session, you can still access its content but you can’t add to it. To
        delete the session and it's content, you use the DeleteSession API operation. For more information about
        sessions, see Store and retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: The unique identifier for the session to end. You can specify either the session's
                sessionId or its Amazon Resource Name (ARN).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}"),
            path_params=[param[str]("sessionIdentifier", session_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EndSessionResponse],
            error_mapper=end_session_error_mapper,
            request_options=request_options,
        )

    async def get_browser_session(
        self, browser_identifier: str, session_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetBrowserSessionResponse, GetBrowserSessionErrorBody]:
        """Retrieves detailed information about a specific browser session in Amazon Bedrock AgentCore. This operation
        returns the session's configuration, current status, associated streams, and metadata. To get a browser session,
        you must specify both the browser identifier and the session ID. The response includes information about the
        session's viewport configuration, timeout settings, and stream endpoints. The following operations are related
        to GetBrowserSession: StartBrowserSession ListBrowserSessions StopBrowserSession

        Args:
            browser_identifier: The unique identifier of the browser associated with the session.
            session_id: The unique identifier of the browser session to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/browsers/{browserIdentifier}/sessions/get"),
            path_params=[param[str]("browserIdentifier", browser_identifier)],
            query_params=[param[str]("sessionId", session_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBrowserSessionResponse],
            error_mapper=get_browser_session_error_mapper,
            request_options=request_options,
        )

    async def get_code_interpreter_session(
        self,
        code_interpreter_identifier: str,
        session_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCodeInterpreterSessionResponse, GetCodeInterpreterSessionErrorBody]:
        """Retrieves detailed information about a specific code interpreter session in Amazon Bedrock AgentCore. This
        operation returns the session's configuration, current status, and metadata. To get a code interpreter session,
        you must specify both the code interpreter identifier and the session ID. The response includes information
        about the session's timeout settings and current status. The following operations are related to
        GetCodeInterpreterSession: StartCodeInterpreterSession ListCodeInterpreterSessions StopCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter associated with the session.
            session_id: The unique identifier of the code interpreter session to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/code-interpreters/{codeInterpreterIdentifier}/sessions/get"),
            path_params=[param[str]("codeInterpreterIdentifier", code_interpreter_identifier)],
            query_params=[param[str]("sessionId", session_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCodeInterpreterSessionResponse],
            error_mapper=get_code_interpreter_session_error_mapper,
            request_options=request_options,
        )

    async def get_session(
        self, session_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSessionResponse, GetSessionErrorBody]:
        """Retrieves details about a specific session. For more information about sessions, see Store and retrieve
        conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: A unique identifier for the session to retrieve. You can specify either the session's
                sessionId or its Amazon Resource Name (ARN).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}/"),
            path_params=[param[str]("sessionIdentifier", session_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSessionResponse],
            error_mapper=get_session_error_mapper,
            request_options=request_options,
        )

    async def invoke_browser(
        self,
        browser_identifier: str,
        x_amzn_browser_session_id: str,
        *,
        body: BrowsersSessionsInvokeRequest | BrowsersSessionsInvokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeBrowserResponse, InvokeBrowserErrorBody]:
        """Invokes an operating system-level action on a browser session in Amazon Bedrock AgentCore. This operation
        provides direct OS-level control over browser sessions, enabling mouse actions, keyboard input, and screenshots
        that the WebSocket-based Chrome DevTools Protocol (CDP) cannot handle — such as interacting with print dialogs,
        context menus, and JavaScript alerts. You send a request with exactly one action in the BrowserAction union, and
        receive a corresponding result in the BrowserActionResult union. The following operations are related to
        InvokeBrowser: StartBrowserSession GetBrowserSession StopBrowserSession

        Args:
            browser_identifier: The unique identifier of the browser associated with the session. This must match the
                identifier used when creating the session with StartBrowserSession.
            x_amzn_browser_session_id: The unique identifier of the browser session on which to perform the action. This
                must be an active session created with StartBrowserSession.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/browsers/{browserIdentifier}/sessions/invoke"),
            path_params=[param[str]("browserIdentifier", browser_identifier)],
            headers=[
                param[str]("x-amzn-browser-session-id", x_amzn_browser_session_id),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[BrowsersSessionsInvokeRequest | BrowsersSessionsInvokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InvokeBrowserResponse],
            error_mapper=invoke_browser_error_mapper,
            request_options=request_options,
        )

    async def list_browser_sessions(
        self,
        browser_identifier: str,
        *,
        body: BrowsersSessionsListRequest | BrowsersSessionsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBrowserSessionsResponse, ListBrowserSessionsErrorBody]:
        """Retrieves a list of browser sessions in Amazon Bedrock AgentCore that match the specified criteria. This
        operation returns summary information about each session, including identifiers, status, and timestamps. You can
        filter the results by browser identifier and session status. The operation supports pagination to handle large
        result sets efficiently. We recommend using pagination to ensure that the operation returns quickly and
        successfully when retrieving large numbers of sessions. The following operations are related to
        ListBrowserSessions: StartBrowserSession GetBrowserSession

        Args:
            browser_identifier: The unique identifier of the browser to list sessions for. If specified, only sessions
                for this browser are returned. If not specified, sessions for all browsers are returned.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/browsers/{browserIdentifier}/sessions/list"),
            path_params=[param[str]("browserIdentifier", browser_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BrowsersSessionsListRequest | BrowsersSessionsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBrowserSessionsResponse],
            error_mapper=list_browser_sessions_error_mapper,
            request_options=request_options,
        )

    async def list_code_interpreter_sessions(
        self,
        code_interpreter_identifier: str,
        *,
        body: CodeInterpretersSessionsListRequest | CodeInterpretersSessionsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCodeInterpreterSessionsResponse, ListCodeInterpreterSessionsErrorBody]:
        """Retrieves a list of code interpreter sessions in Amazon Bedrock AgentCore that match the specified criteria.
        This operation returns summary information about each session, including identifiers, status, and timestamps.
        You can filter the results by code interpreter identifier and session status. The operation supports pagination
        to handle large result sets efficiently. We recommend using pagination to ensure that the operation returns
        quickly and successfully when retrieving large numbers of sessions. The following operations are related to
        ListCodeInterpreterSessions: StartCodeInterpreterSession GetCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter to list sessions for. If
                specified, only sessions for this code interpreter are returned. If not specified, sessions for all code
                interpreters are returned.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/code-interpreters/{codeInterpreterIdentifier}/sessions/list"),
            path_params=[param[str]("codeInterpreterIdentifier", code_interpreter_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodeInterpretersSessionsListRequest | CodeInterpretersSessionsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCodeInterpreterSessionsResponse],
            error_mapper=list_code_interpreter_sessions_error_mapper,
            request_options=request_options,
        )

    async def list_events(
        self,
        memory_id: str,
        session_id: str,
        actor_id: str,
        *,
        body: MemoriesActorSessionsSessionIdRequest | MemoriesActorSessionsSessionIdRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEventsOutput, ListEventsErrorBody]:
        """Lists events in an AgentCore Memory resource based on specified criteria. We recommend using pagination to
        ensure that the operation returns quickly and successfully. To use this operation, you must have the
        bedrock-agentcore:ListEvents permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource for which to list events.
            session_id: The identifier of the session for which to list events.
            actor_id: The identifier of the actor for which to list events.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/actor/{actorId}/sessions/{sessionId}"),
            path_params=[
                param[str]("memoryId", memory_id),
                param[str]("sessionId", session_id),
                param[str]("actorId", actor_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesActorSessionsSessionIdRequest | MemoriesActorSessionsSessionIdRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEventsOutput],
            error_mapper=list_events_error_mapper,
            request_options=request_options,
        )

    async def list_sessions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSessionsResponse, ListSessionsErrorBody]:
        """Lists all sessions in your Amazon Web Services account. For more information about sessions, see Store and
        retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/sessions/"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSessionsResponse],
            error_mapper=list_sessions_error_mapper,
            request_options=request_options,
        )

    async def list_sessions_amazon_bedrock_sessions_api(
        self,
        memory_id: str,
        actor_id: str,
        *,
        body: MemoriesActorSessionsRequest | MemoriesActorSessionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSessionsOutput, ListSessionsAmazonBedrockSessionsApiErrorBody]:
        """Lists sessions in an AgentCore Memory resource based on specified criteria. We recommend using pagination to
        ensure that the operation returns quickly and successfully. Empty sessions are automatically deleted after one
        day. To use this operation, you must have the bedrock-agentcore:ListSessions permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource for which to list sessions.
            actor_id: The identifier of the actor for which to list sessions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/actor/{actorId}/sessions"),
            path_params=[param[str]("memoryId", memory_id), param[str]("actorId", actor_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesActorSessionsRequest | MemoriesActorSessionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSessionsOutput],
            error_mapper=list_sessions_amazon_bedrock_sessions_api_error_mapper,
            request_options=request_options,
        )

    async def start_browser_session(
        self,
        browser_identifier: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: BrowsersSessionsStartRequest | BrowsersSessionsStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartBrowserSessionResponse, StartBrowserSessionErrorBody]:
        """Creates and initializes a browser session in Amazon Bedrock AgentCore. The session enables agents to navigate
        and interact with web content, extract information from websites, and perform web-based tasks as part of their
        response generation. To create a session, you must specify a browser identifier and a name. You can also
        configure the viewport dimensions to control the visible area of web content. The session remains active until
        it times out or you explicitly stop it using the StopBrowserSession operation. The following operations are
        related to StartBrowserSession: GetBrowserSession UpdateBrowserStream SaveBrowserSessionProfile
        StopBrowserSession InvokeBrowser

        Args:
            browser_identifier: The unique identifier of the browser to use for this session. This identifier specifies
                which browser environment to initialize for the session.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/browsers/{browserIdentifier}/sessions/start"),
            path_params=[param[str]("browserIdentifier", browser_identifier)],
            headers=[
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("traceparent", traceparent),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[BrowsersSessionsStartRequest | BrowsersSessionsStartRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartBrowserSessionResponse],
            error_mapper=start_browser_session_error_mapper,
            request_options=request_options,
        )

    async def start_code_interpreter_session(
        self,
        code_interpreter_identifier: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: CodeInterpretersSessionsStartRequest | CodeInterpretersSessionsStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartCodeInterpreterSessionResponse, StartCodeInterpreterSessionErrorBody]:
        """Creates and initializes a code interpreter session in Amazon Bedrock AgentCore. The session enables agents to
        execute code as part of their response generation, supporting programming languages such as Python for data
        analysis, visualization, and computation tasks. To create a session, you must specify a code interpreter
        identifier and a name. The session remains active until it times out or you explicitly stop it using the
        StopCodeInterpreterSession operation. The following operations are related to StartCodeInterpreterSession:
        InvokeCodeInterpreter GetCodeInterpreterSession StopCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter to use for this session. This
                identifier specifies which code interpreter environment to initialize for the session.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/code-interpreters/{codeInterpreterIdentifier}/sessions/start"),
            path_params=[param[str]("codeInterpreterIdentifier", code_interpreter_identifier)],
            headers=[
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("traceparent", traceparent),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CodeInterpretersSessionsStartRequest | CodeInterpretersSessionsStartRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartCodeInterpreterSessionResponse],
            error_mapper=start_code_interpreter_session_error_mapper,
            request_options=request_options,
        )

    async def stop_browser_session(
        self,
        browser_identifier: str,
        session_id: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: BrowsersSessionsStopRequest | BrowsersSessionsStopRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StopBrowserSessionResponse, StopBrowserSessionErrorBody]:
        """Terminates an active browser session in Amazon Bedrock AgentCore. This operation stops the session, releases
        associated resources, and makes the session unavailable for further use. To stop a browser session, you must
        specify both the browser identifier and the session ID. Once stopped, a session cannot be restarted; you must
        create a new session using StartBrowserSession. The following operations are related to StopBrowserSession:
        StartBrowserSession GetBrowserSession

        Args:
            browser_identifier: The unique identifier of the browser associated with the session.
            session_id: The unique identifier of the browser session to stop.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/browsers/{browserIdentifier}/sessions/stop"),
            path_params=[param[str]("browserIdentifier", browser_identifier)],
            query_params=[param[str]("sessionId", session_id)],
            headers=[
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("traceparent", traceparent),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[BrowsersSessionsStopRequest | BrowsersSessionsStopRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopBrowserSessionResponse],
            error_mapper=stop_browser_session_error_mapper,
            request_options=request_options,
        )

    async def stop_code_interpreter_session(
        self,
        code_interpreter_identifier: str,
        session_id: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: CodeInterpretersSessionsStopRequest | CodeInterpretersSessionsStopRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StopCodeInterpreterSessionResponse, StopCodeInterpreterSessionErrorBody]:
        """Terminates an active code interpreter session in Amazon Bedrock AgentCore. This operation stops the session,
        releases associated resources, and makes the session unavailable for further use. To stop a code interpreter
        session, you must specify both the code interpreter identifier and the session ID. Once stopped, a session
        cannot be restarted; you must create a new session using StartCodeInterpreterSession. The following operations
        are related to StopCodeInterpreterSession: StartCodeInterpreterSession GetCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter associated with the session.
            session_id: The unique identifier of the code interpreter session to stop.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/code-interpreters/{codeInterpreterIdentifier}/sessions/stop"),
            path_params=[param[str]("codeInterpreterIdentifier", code_interpreter_identifier)],
            query_params=[param[str]("sessionId", session_id)],
            headers=[
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("traceparent", traceparent),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CodeInterpretersSessionsStopRequest | CodeInterpretersSessionsStopRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopCodeInterpreterSessionResponse],
            error_mapper=stop_code_interpreter_session_error_mapper,
            request_options=request_options,
        )

    async def update_browser_stream(
        self,
        browser_identifier: str,
        session_id: str,
        *,
        body: BrowsersSessionsStreamsUpdateRequest | BrowsersSessionsStreamsUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateBrowserStreamResponse, UpdateBrowserStreamErrorBody]:
        """Updates a browser stream. To use this operation, you must have permissions to perform the
        bedrock:UpdateBrowserStream action.

        Args:
            browser_identifier: The identifier of the browser.
            session_id: The identifier of the browser session.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/browsers/{browserIdentifier}/sessions/streams/update"),
            path_params=[param[str]("browserIdentifier", browser_identifier)],
            query_params=[param[str]("sessionId", session_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BrowsersSessionsStreamsUpdateRequest | BrowsersSessionsStreamsUpdateRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateBrowserStreamResponse],
            error_mapper=update_browser_stream_error_mapper,
            request_options=request_options,
        )

    async def update_session(
        self,
        session_identifier: str,
        *,
        body: SessionsRequestUpdateSession | SessionsRequestUpdateSessionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSessionResponse, UpdateSessionErrorBody]:
        """Updates the metadata or encryption settings of a session. For more information about sessions, see Store and
        retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            session_identifier: The unique identifier of the session to modify. You can specify either the session's
                sessionId or its Amazon Resource Name (ARN).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}/"),
            path_params=[param[str]("sessionIdentifier", session_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SessionsRequestUpdateSession | SessionsRequestUpdateSessionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateSessionResponse],
            error_mapper=update_session_error_mapper,
            request_options=request_options,
        )
