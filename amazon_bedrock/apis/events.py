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
from ..errors.create_event_error import CreateEventErrorBody, create_event_error_mapper
from ..errors.delete_event_error import DeleteEventErrorBody, delete_event_error_mapper
from ..errors.get_event_error import GetEventErrorBody, get_event_error_mapper
from ..errors.list_flow_execution_events_error import (
    ListFlowExecutionEventsErrorBody,
    list_flow_execution_events_error_mapper,
)
from ..models.create_event_output import CreateEventOutput
from ..models.delete_event_output import DeleteEventOutput
from ..models.enums.event_type import EventTypeOrStr
from ..models.get_event_output import GetEventOutput
from ..models.list_flow_execution_events_response import ListFlowExecutionEventsResponse
from ..models.memories_events_request import MemoriesEventsRequest, MemoriesEventsRequestDict
from ..server.server import Server


class Events:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EventsWithRawResponse(client, server, auth)

    def create_event(
        self,
        memory_id: str,
        *,
        body: MemoriesEventsRequest | MemoriesEventsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateEventOutput:
        """Creates an event in an AgentCore Memory resource. Events represent interactions or activities that occur
        within a session and are associated with specific actors. To use this operation, you must have the
        bedrock-agentcore:CreateEvent permission. This operation is subject to request rate limiting.

        Args:
            memory_id: The identifier of the AgentCore Memory resource in which to create the event.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; ValidationException ResourceNotFoundException
                RetryableConflictException ServiceException ServiceQuotaExceededException ThrottledException ``error``
                is ``InvalidInputException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RetryableConflictException | ThrottledException | ServiceException |
                RawError``."""
        return unwrap(self._with_raw_response.create_event(memory_id, body=body, request_options=request_options))

    def delete_event(
        self,
        memory_id: str,
        session_id: str,
        event_id: str,
        actor_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteEventOutput:
        """Deletes an event from an AgentCore Memory resource. When you delete an event, it is permanently removed. To
        use this operation, you must have the bedrock-agentcore:DeleteEvent permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource from which to delete the event.
            session_id: The identifier of the session containing the event to delete.
            event_id: The identifier of the event to delete.
            actor_id: The identifier of the actor associated with the event to delete.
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
            self._with_raw_response.delete_event(
                memory_id, session_id, event_id, actor_id, request_options=request_options
            ),
        )

    def get_event(
        self,
        memory_id: str,
        session_id: str,
        actor_id: str,
        event_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetEventOutput:
        """Retrieves information about a specific event in an AgentCore Memory resource. To use this operation, you must
        have the bedrock-agentcore:GetEvent permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource containing the event.
            session_id: The identifier of the session containing the event.
            actor_id: The identifier of the actor associated with the event.
            event_id: The identifier of the event to retrieve.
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
            self._with_raw_response.get_event(
                memory_id, session_id, actor_id, event_id, request_options=request_options
            ),
        )

    def list_flow_execution_events(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        execution_identifier: str,
        event_type: EventTypeOrStr,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFlowExecutionEventsResponse:
        """Lists events that occurred during a flow execution. Events provide detailed information about the execution
        progress, including node inputs and outputs, flow inputs and outputs, condition results, and failure events.
        Flow executions is in preview release for Amazon Bedrock and is subject to change.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias used for the execution.
            execution_identifier: The unique identifier of the flow execution.
            event_type: The type of events to retrieve. Specify Node for node-level events or Flow for flow-level
                events.
            max_results: The maximum number of events to return in a single response. If more events exist than the
                specified maxResults value, a token is included in the response so that the remaining results can be
                retrieved.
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
            self._with_raw_response.list_flow_execution_events(
                flow_identifier,
                flow_alias_identifier,
                execution_identifier,
                event_type,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> EventsWithRawResponse:
        return self._with_raw_response


class AsyncEvents:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEventsWithRawResponse(client, server, auth)

    async def create_event(
        self,
        memory_id: str,
        *,
        body: MemoriesEventsRequest | MemoriesEventsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateEventOutput:
        """Creates an event in an AgentCore Memory resource. Events represent interactions or activities that occur
        within a session and are associated with specific actors. To use this operation, you must have the
        bedrock-agentcore:CreateEvent permission. This operation is subject to request rate limiting.

        Args:
            memory_id: The identifier of the AgentCore Memory resource in which to create the event.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; ValidationException ResourceNotFoundException
                RetryableConflictException ServiceException ServiceQuotaExceededException ThrottledException ``error``
                is ``InvalidInputException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RetryableConflictException | ThrottledException | ServiceException |
                RawError``."""
        return unwrap(await self._with_raw_response.create_event(memory_id, body=body, request_options=request_options))

    async def delete_event(
        self,
        memory_id: str,
        session_id: str,
        event_id: str,
        actor_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteEventOutput:
        """Deletes an event from an AgentCore Memory resource. When you delete an event, it is permanently removed. To
        use this operation, you must have the bedrock-agentcore:DeleteEvent permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource from which to delete the event.
            session_id: The identifier of the session containing the event to delete.
            event_id: The identifier of the event to delete.
            actor_id: The identifier of the actor associated with the event to delete.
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
            await self._with_raw_response.delete_event(
                memory_id, session_id, event_id, actor_id, request_options=request_options
            ),
        )

    async def get_event(
        self,
        memory_id: str,
        session_id: str,
        actor_id: str,
        event_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetEventOutput:
        """Retrieves information about a specific event in an AgentCore Memory resource. To use this operation, you must
        have the bedrock-agentcore:GetEvent permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource containing the event.
            session_id: The identifier of the session containing the event.
            actor_id: The identifier of the actor associated with the event.
            event_id: The identifier of the event to retrieve.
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
            await self._with_raw_response.get_event(
                memory_id, session_id, actor_id, event_id, request_options=request_options
            ),
        )

    async def list_flow_execution_events(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        execution_identifier: str,
        event_type: EventTypeOrStr,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFlowExecutionEventsResponse:
        """Lists events that occurred during a flow execution. Events provide detailed information about the execution
        progress, including node inputs and outputs, flow inputs and outputs, condition results, and failure events.
        Flow executions is in preview release for Amazon Bedrock and is subject to change.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias used for the execution.
            execution_identifier: The unique identifier of the flow execution.
            event_type: The type of events to retrieve. Specify Node for node-level events or Flow for flow-level
                events.
            max_results: The maximum number of events to return in a single response. If more events exist than the
                specified maxResults value, a token is included in the response so that the remaining results can be
                retrieved.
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
            await self._with_raw_response.list_flow_execution_events(
                flow_identifier,
                flow_alias_identifier,
                execution_identifier,
                event_type,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEventsWithRawResponse:
        return self._with_raw_response


class EventsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_event(
        self,
        memory_id: str,
        *,
        body: MemoriesEventsRequest | MemoriesEventsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEventOutput, CreateEventErrorBody]:
        """Creates an event in an AgentCore Memory resource. Events represent interactions or activities that occur
        within a session and are associated with specific actors. To use this operation, you must have the
        bedrock-agentcore:CreateEvent permission. This operation is subject to request rate limiting.

        Args:
            memory_id: The identifier of the AgentCore Memory resource in which to create the event.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/events"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesEventsRequest | MemoriesEventsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateEventOutput],
            error_mapper=create_event_error_mapper,
            request_options=request_options,
        )

    def delete_event(
        self,
        memory_id: str,
        session_id: str,
        event_id: str,
        actor_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteEventOutput, DeleteEventErrorBody]:
        """Deletes an event from an AgentCore Memory resource. When you delete an event, it is permanently removed. To
        use this operation, you must have the bedrock-agentcore:DeleteEvent permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource from which to delete the event.
            session_id: The identifier of the session containing the event to delete.
            event_id: The identifier of the event to delete.
            actor_id: The identifier of the actor associated with the event to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memories/{memoryId}/actor/{actorId}/sessions/{sessionId}/events/{eventId}"
            ),
            path_params=[
                param[str]("memoryId", memory_id),
                param[str]("sessionId", session_id),
                param[str]("eventId", event_id),
                param[str]("actorId", actor_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteEventOutput],
            error_mapper=delete_event_error_mapper,
            request_options=request_options,
        )

    def get_event(
        self,
        memory_id: str,
        session_id: str,
        actor_id: str,
        event_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEventOutput, GetEventErrorBody]:
        """Retrieves information about a specific event in an AgentCore Memory resource. To use this operation, you must
        have the bedrock-agentcore:GetEvent permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource containing the event.
            session_id: The identifier of the session containing the event.
            actor_id: The identifier of the actor associated with the event.
            event_id: The identifier of the event to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memories/{memoryId}/actor/{actorId}/sessions/{sessionId}/events/{eventId}"
            ),
            path_params=[
                param[str]("memoryId", memory_id),
                param[str]("sessionId", session_id),
                param[str]("actorId", actor_id),
                param[str]("eventId", event_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEventOutput],
            error_mapper=get_event_error_mapper,
            request_options=request_options,
        )

    def list_flow_execution_events(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        execution_identifier: str,
        event_type: EventTypeOrStr,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFlowExecutionEventsResponse, ListFlowExecutionEventsErrorBody]:
        """Lists events that occurred during a flow execution. Events provide detailed information about the execution
        progress, including node inputs and outputs, flow inputs and outputs, condition results, and failure events.
        Flow executions is in preview release for Amazon Bedrock and is subject to change.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias used for the execution.
            execution_identifier: The unique identifier of the flow execution.
            event_type: The type of events to retrieve. Specify Node for node-level events or Flow for flow-level
                events.
            max_results: The maximum number of events to return in a single response. If more events exist than the
                specified maxResults value, a token is included in the response so that the remaining results can be
                retrieved.
            next_token: A token to retrieve the next set of results. This value is returned in the response if more
                results are available.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary(
                "/flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions/{executionIdentifier}/events"
            ),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("flowAliasIdentifier", flow_alias_identifier),
                param[str]("executionIdentifier", execution_identifier),
            ],
            query_params=[
                param[EventTypeOrStr]("eventType", event_type),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFlowExecutionEventsResponse],
            error_mapper=list_flow_execution_events_error_mapper,
            request_options=request_options,
        )


class AsyncEventsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_event(
        self,
        memory_id: str,
        *,
        body: MemoriesEventsRequest | MemoriesEventsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEventOutput, CreateEventErrorBody]:
        """Creates an event in an AgentCore Memory resource. Events represent interactions or activities that occur
        within a session and are associated with specific actors. To use this operation, you must have the
        bedrock-agentcore:CreateEvent permission. This operation is subject to request rate limiting.

        Args:
            memory_id: The identifier of the AgentCore Memory resource in which to create the event.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/events"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesEventsRequest | MemoriesEventsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateEventOutput],
            error_mapper=create_event_error_mapper,
            request_options=request_options,
        )

    async def delete_event(
        self,
        memory_id: str,
        session_id: str,
        event_id: str,
        actor_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteEventOutput, DeleteEventErrorBody]:
        """Deletes an event from an AgentCore Memory resource. When you delete an event, it is permanently removed. To
        use this operation, you must have the bedrock-agentcore:DeleteEvent permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource from which to delete the event.
            session_id: The identifier of the session containing the event to delete.
            event_id: The identifier of the event to delete.
            actor_id: The identifier of the actor associated with the event to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/memories/{memoryId}/actor/{actorId}/sessions/{sessionId}/events/{eventId}"
            ),
            path_params=[
                param[str]("memoryId", memory_id),
                param[str]("sessionId", session_id),
                param[str]("eventId", event_id),
                param[str]("actorId", actor_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteEventOutput],
            error_mapper=delete_event_error_mapper,
            request_options=request_options,
        )

    async def get_event(
        self,
        memory_id: str,
        session_id: str,
        actor_id: str,
        event_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEventOutput, GetEventErrorBody]:
        """Retrieves information about a specific event in an AgentCore Memory resource. To use this operation, you must
        have the bedrock-agentcore:GetEvent permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource containing the event.
            session_id: The identifier of the session containing the event.
            actor_id: The identifier of the actor associated with the event.
            event_id: The identifier of the event to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/memories/{memoryId}/actor/{actorId}/sessions/{sessionId}/events/{eventId}"
            ),
            path_params=[
                param[str]("memoryId", memory_id),
                param[str]("sessionId", session_id),
                param[str]("actorId", actor_id),
                param[str]("eventId", event_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEventOutput],
            error_mapper=get_event_error_mapper,
            request_options=request_options,
        )

    async def list_flow_execution_events(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        execution_identifier: str,
        event_type: EventTypeOrStr,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFlowExecutionEventsResponse, ListFlowExecutionEventsErrorBody]:
        """Lists events that occurred during a flow execution. Events provide detailed information about the execution
        progress, including node inputs and outputs, flow inputs and outputs, condition results, and failure events.
        Flow executions is in preview release for Amazon Bedrock and is subject to change.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias used for the execution.
            execution_identifier: The unique identifier of the flow execution.
            event_type: The type of events to retrieve. Specify Node for node-level events or Flow for flow-level
                events.
            max_results: The maximum number of events to return in a single response. If more events exist than the
                specified maxResults value, a token is included in the response so that the remaining results can be
                retrieved.
            next_token: A token to retrieve the next set of results. This value is returned in the response if more
                results are available.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary(
                "/flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions/{executionIdentifier}/events"
            ),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("flowAliasIdentifier", flow_alias_identifier),
                param[str]("executionIdentifier", execution_identifier),
            ],
            query_params=[
                param[EventTypeOrStr]("eventType", event_type),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFlowExecutionEventsResponse],
            error_mapper=list_flow_execution_events_error_mapper,
            request_options=request_options,
        )
