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
from ..errors.get_invocation_step_error import GetInvocationStepErrorBody, get_invocation_step_error_mapper
from ..errors.list_invocation_steps_error import ListInvocationStepsErrorBody, list_invocation_steps_error_mapper
from ..errors.put_invocation_step_error import PutInvocationStepErrorBody, put_invocation_step_error_mapper
from ..models.get_invocation_step_response import GetInvocationStepResponse
from ..models.list_invocation_steps_response import ListInvocationStepsResponse
from ..models.put_invocation_step_response import PutInvocationStepResponse
from ..models.sessions_invocation_steps_request import (
    SessionsInvocationStepsRequest,
    SessionsInvocationStepsRequestDict,
)
from ..models.sessions_invocation_steps_request_get_invocation_step import (
    SessionsInvocationStepsRequestGetInvocationStep,
    SessionsInvocationStepsRequestGetInvocationStepDict,
)
from ..models.sessions_invocation_steps_request_list_invocation_steps import (
    SessionsInvocationStepsRequestListInvocationSteps,
    SessionsInvocationStepsRequestListInvocationStepsDict,
)
from ..server.server import Server


class Invocationsteps:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InvocationstepsWithRawResponse(client, server, auth)

    def get_invocation_step(
        self,
        invocation_step_id: str,
        session_identifier: str,
        *,
        body: (
            SessionsInvocationStepsRequestGetInvocationStep | SessionsInvocationStepsRequestGetInvocationStepDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetInvocationStepResponse:
        """Retrieves the details of a specific invocation step within an invocation in a session. For more information
        about sessions, see Store and retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            invocation_step_id: The unique identifier (in UUID format) for the specific invocation step to retrieve.
            session_identifier: The unique identifier for the invocation step's associated session. You can specify
                either the session's sessionId or its Amazon Resource Name (ARN).
            body: The request body.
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
            self._with_raw_response.get_invocation_step(
                invocation_step_id, session_identifier, body=body, request_options=request_options
            ),
        )

    def list_invocation_steps(
        self,
        session_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: (
            SessionsInvocationStepsRequestListInvocationSteps
            | SessionsInvocationStepsRequestListInvocationStepsDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListInvocationStepsResponse:
        """Lists all invocation steps associated with a session and optionally, an invocation within the session. For
        more information about sessions, see Store and retrieve conversation history and context with Amazon Bedrock
        sessions.

        Args:
            session_identifier: The unique identifier for the session associated with the invocation steps. You can
                specify either the session's sessionId or its Amazon Resource Name (ARN).
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            body: The request body.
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
            self._with_raw_response.list_invocation_steps(
                session_identifier,
                next_token=next_token,
                max_results=max_results,
                body=body,
                request_options=request_options,
            ),
        )

    def put_invocation_step(
        self,
        session_identifier: str,
        *,
        body: SessionsInvocationStepsRequest | SessionsInvocationStepsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutInvocationStepResponse:
        """Add an invocation step to an invocation in a session. An invocation step stores fine-grained state
        checkpoints, including text and images, for each interaction. For more information about sessions, see Store and
        retrieve conversation history and context with Amazon Bedrock sessions. Related APIs: GetInvocationStep
        ListInvocationSteps ListInvocations ListSessions

        Args:
            session_identifier: The unique identifier for the session to add the invocation step to. You can specify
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
            self._with_raw_response.put_invocation_step(session_identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> InvocationstepsWithRawResponse:
        return self._with_raw_response


class AsyncInvocationsteps:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInvocationstepsWithRawResponse(client, server, auth)

    async def get_invocation_step(
        self,
        invocation_step_id: str,
        session_identifier: str,
        *,
        body: (
            SessionsInvocationStepsRequestGetInvocationStep | SessionsInvocationStepsRequestGetInvocationStepDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetInvocationStepResponse:
        """Retrieves the details of a specific invocation step within an invocation in a session. For more information
        about sessions, see Store and retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            invocation_step_id: The unique identifier (in UUID format) for the specific invocation step to retrieve.
            session_identifier: The unique identifier for the invocation step's associated session. You can specify
                either the session's sessionId or its Amazon Resource Name (ARN).
            body: The request body.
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
            await self._with_raw_response.get_invocation_step(
                invocation_step_id, session_identifier, body=body, request_options=request_options
            ),
        )

    async def list_invocation_steps(
        self,
        session_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: (
            SessionsInvocationStepsRequestListInvocationSteps
            | SessionsInvocationStepsRequestListInvocationStepsDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListInvocationStepsResponse:
        """Lists all invocation steps associated with a session and optionally, an invocation within the session. For
        more information about sessions, see Store and retrieve conversation history and context with Amazon Bedrock
        sessions.

        Args:
            session_identifier: The unique identifier for the session associated with the invocation steps. You can
                specify either the session's sessionId or its Amazon Resource Name (ARN).
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            body: The request body.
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
            await self._with_raw_response.list_invocation_steps(
                session_identifier,
                next_token=next_token,
                max_results=max_results,
                body=body,
                request_options=request_options,
            ),
        )

    async def put_invocation_step(
        self,
        session_identifier: str,
        *,
        body: SessionsInvocationStepsRequest | SessionsInvocationStepsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutInvocationStepResponse:
        """Add an invocation step to an invocation in a session. An invocation step stores fine-grained state
        checkpoints, including text and images, for each interaction. For more information about sessions, see Store and
        retrieve conversation history and context with Amazon Bedrock sessions. Related APIs: GetInvocationStep
        ListInvocationSteps ListInvocations ListSessions

        Args:
            session_identifier: The unique identifier for the session to add the invocation step to. You can specify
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
            await self._with_raw_response.put_invocation_step(
                session_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncInvocationstepsWithRawResponse:
        return self._with_raw_response


class InvocationstepsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_invocation_step(
        self,
        invocation_step_id: str,
        session_identifier: str,
        *,
        body: (
            SessionsInvocationStepsRequestGetInvocationStep | SessionsInvocationStepsRequestGetInvocationStepDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetInvocationStepResponse, GetInvocationStepErrorBody]:
        """Retrieves the details of a specific invocation step within an invocation in a session. For more information
        about sessions, see Store and retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            invocation_step_id: The unique identifier (in UUID format) for the specific invocation step to retrieve.
            session_identifier: The unique identifier for the invocation step's associated session. You can specify
                either the session's sessionId or its Amazon Resource Name (ARN).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}/invocationSteps/{invocationStepId}"),
            path_params=[
                param[str]("invocationStepId", invocation_step_id),
                param[str]("sessionIdentifier", session_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    SessionsInvocationStepsRequestGetInvocationStep
                    | SessionsInvocationStepsRequestGetInvocationStepDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetInvocationStepResponse],
            error_mapper=get_invocation_step_error_mapper,
            request_options=request_options,
        )

    def list_invocation_steps(
        self,
        session_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: (
            SessionsInvocationStepsRequestListInvocationSteps
            | SessionsInvocationStepsRequestListInvocationStepsDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInvocationStepsResponse, ListInvocationStepsErrorBody]:
        """Lists all invocation steps associated with a session and optionally, an invocation within the session. For
        more information about sessions, see Store and retrieve conversation history and context with Amazon Bedrock
        sessions.

        Args:
            session_identifier: The unique identifier for the session associated with the invocation steps. You can
                specify either the session's sessionId or its Amazon Resource Name (ARN).
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}/invocationSteps/"),
            path_params=[param[str]("sessionIdentifier", session_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    SessionsInvocationStepsRequestListInvocationSteps
                    | SessionsInvocationStepsRequestListInvocationStepsDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListInvocationStepsResponse],
            error_mapper=list_invocation_steps_error_mapper,
            request_options=request_options,
        )

    def put_invocation_step(
        self,
        session_identifier: str,
        *,
        body: SessionsInvocationStepsRequest | SessionsInvocationStepsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutInvocationStepResponse, PutInvocationStepErrorBody]:
        """Add an invocation step to an invocation in a session. An invocation step stores fine-grained state
        checkpoints, including text and images, for each interaction. For more information about sessions, see Store and
        retrieve conversation history and context with Amazon Bedrock sessions. Related APIs: GetInvocationStep
        ListInvocationSteps ListInvocations ListSessions

        Args:
            session_identifier: The unique identifier for the session to add the invocation step to. You can specify
                either the session's sessionId or its Amazon Resource Name (ARN).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}/invocationSteps/"),
            path_params=[param[str]("sessionIdentifier", session_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SessionsInvocationStepsRequest | SessionsInvocationStepsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutInvocationStepResponse],
            error_mapper=put_invocation_step_error_mapper,
            request_options=request_options,
        )


class AsyncInvocationstepsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_invocation_step(
        self,
        invocation_step_id: str,
        session_identifier: str,
        *,
        body: (
            SessionsInvocationStepsRequestGetInvocationStep | SessionsInvocationStepsRequestGetInvocationStepDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetInvocationStepResponse, GetInvocationStepErrorBody]:
        """Retrieves the details of a specific invocation step within an invocation in a session. For more information
        about sessions, see Store and retrieve conversation history and context with Amazon Bedrock sessions.

        Args:
            invocation_step_id: The unique identifier (in UUID format) for the specific invocation step to retrieve.
            session_identifier: The unique identifier for the invocation step's associated session. You can specify
                either the session's sessionId or its Amazon Resource Name (ARN).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}/invocationSteps/{invocationStepId}"),
            path_params=[
                param[str]("invocationStepId", invocation_step_id),
                param[str]("sessionIdentifier", session_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    SessionsInvocationStepsRequestGetInvocationStep
                    | SessionsInvocationStepsRequestGetInvocationStepDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetInvocationStepResponse],
            error_mapper=get_invocation_step_error_mapper,
            request_options=request_options,
        )

    async def list_invocation_steps(
        self,
        session_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: (
            SessionsInvocationStepsRequestListInvocationSteps
            | SessionsInvocationStepsRequestListInvocationStepsDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInvocationStepsResponse, ListInvocationStepsErrorBody]:
        """Lists all invocation steps associated with a session and optionally, an invocation within the session. For
        more information about sessions, see Store and retrieve conversation history and context with Amazon Bedrock
        sessions.

        Args:
            session_identifier: The unique identifier for the session associated with the invocation steps. You can
                specify either the session's sessionId or its Amazon Resource Name (ARN).
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}/invocationSteps/"),
            path_params=[param[str]("sessionIdentifier", session_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    SessionsInvocationStepsRequestListInvocationSteps
                    | SessionsInvocationStepsRequestListInvocationStepsDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListInvocationStepsResponse],
            error_mapper=list_invocation_steps_error_mapper,
            request_options=request_options,
        )

    async def put_invocation_step(
        self,
        session_identifier: str,
        *,
        body: SessionsInvocationStepsRequest | SessionsInvocationStepsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutInvocationStepResponse, PutInvocationStepErrorBody]:
        """Add an invocation step to an invocation in a session. An invocation step stores fine-grained state
        checkpoints, including text and images, for each interaction. For more information about sessions, see Store and
        retrieve conversation history and context with Amazon Bedrock sessions. Related APIs: GetInvocationStep
        ListInvocationSteps ListInvocations ListSessions

        Args:
            session_identifier: The unique identifier for the session to add the invocation step to. You can specify
                either the session's sessionId or its Amazon Resource Name (ARN).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/sessions/{sessionIdentifier}/invocationSteps/"),
            path_params=[param[str]("sessionIdentifier", session_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SessionsInvocationStepsRequest | SessionsInvocationStepsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutInvocationStepResponse],
            error_mapper=put_invocation_step_error_mapper,
            request_options=request_options,
        )
