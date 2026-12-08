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
from ..errors.create_retrieval_instruction_error import (
    CreateRetrievalInstructionErrorBody,
    create_retrieval_instruction_error_mapper,
)
from ..errors.delete_retrieval_instruction_error import (
    DeleteRetrievalInstructionErrorBody,
    delete_retrieval_instruction_error_mapper,
)
from ..errors.get_retrieval_instruction_error import (
    GetRetrievalInstructionErrorBody,
    get_retrieval_instruction_error_mapper,
)
from ..errors.list_retrieval_instructions_error import (
    ListRetrievalInstructionsErrorBody,
    list_retrieval_instructions_error_mapper,
)
from ..errors.update_retrieval_instruction_error import (
    UpdateRetrievalInstructionErrorBody,
    update_retrieval_instruction_error_mapper,
)
from ..models.create_retrieval_instruction_response import CreateRetrievalInstructionResponse
from ..models.delete_retrieval_instruction_response import DeleteRetrievalInstructionResponse
from ..models.enums.status_list_retrieval_instructions import StatusListRetrievalInstructionsOrStr
from ..models.get_retrieval_instruction_response import GetRetrievalInstructionResponse
from ..models.list_retrieval_instructions_response import ListRetrievalInstructionsResponse
from ..models.retrievalinstructions_request import RetrievalinstructionsRequest, RetrievalinstructionsRequestDict
from ..models.retrievalinstructions_request_update_retrieval_instruction import (
    RetrievalinstructionsRequestUpdateRetrievalInstruction,
    RetrievalinstructionsRequestUpdateRetrievalInstructionDict,
)
from ..models.update_retrieval_instruction_response import UpdateRetrievalInstructionResponse
from ..server.server import Server


class Retrievalinstructions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RetrievalinstructionsWithRawResponse(client, server, auth)

    def create_retrieval_instruction(
        self,
        *,
        body: RetrievalinstructionsRequest | RetrievalinstructionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRetrievalInstructionResponse:
        """Creates a new retrieval instruction. The retrieval instruction is usable once its status becomes ACTIVE. Use
        GetRetrievalInstruction to check whether it is ready.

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
        return unwrap(self._with_raw_response.create_retrieval_instruction(body=body, request_options=request_options))

    def delete_retrieval_instruction(
        self,
        retrieval_instruction_id: str,
        *,
        retrieval_instruction_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteRetrievalInstructionResponse:
        """Deletes a retrieval instruction or a single version of it. Omit retrievalInstructionVersion to delete the
        retrieval instruction itself; the service rejects that request with ConflictException while the retrieval
        instruction has versions or while lastTransitionStatus is CREATING or UPDATING. Specify
        retrievalInstructionVersion to delete only that version; the retrieval instruction and its other versions are
        unaffected.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction to delete.
            retrieval_instruction_version: The version to delete. Omit this field to delete the retrieval instruction
                itself, which you can do only when it has no versions; while any version exists the service rejects the
                request with ConflictException. You cannot delete DRAFT on its own; deleting the retrieval instruction
                removes it.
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
            self._with_raw_response.delete_retrieval_instruction(
                retrieval_instruction_id,
                retrieval_instruction_version=retrieval_instruction_version,
                request_options=request_options,
            ),
        )

    def get_retrieval_instruction(
        self,
        retrieval_instruction_id: str,
        *,
        retrieval_instruction_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetRetrievalInstructionResponse:
        """Gets a retrieval instruction. Also used to poll the terminal reporting of an asynchronous create or update.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction to get.
            retrieval_instruction_version: The version to return: a version number, or DRAFT for the retrieval
                instruction's current reviewed content. When omitted, DRAFT is used. This default is permanent: omitting
                retrievalInstructionVersion will never resolve to a numbered version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_retrieval_instruction(
                retrieval_instruction_id,
                retrieval_instruction_version=retrieval_instruction_version,
                request_options=request_options,
            ),
        )

    def list_retrieval_instructions(
        self,
        *,
        status: StatusListRetrievalInstructionsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRetrievalInstructionsResponse:
        """Lists the retrieval instructions in the caller's account. Results are paginated. Use the nextToken parameter
        to retrieve additional results.

        Args:
            status: Return only instructions with this availability status.
            max_results: The maximum number of results to return in a single page. The effective upper bound is enforced
                service-side.
            next_token: The pagination token from a previous ListRetrievalInstructions response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_retrieval_instructions(
                status=status, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_retrieval_instruction(
        self,
        retrieval_instruction_id: str,
        *,
        body: (
            RetrievalinstructionsRequestUpdateRetrievalInstruction
            | RetrievalinstructionsRequestUpdateRetrievalInstructionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRetrievalInstructionResponse:
        """Updates the content of a retrieval instruction. The update is processed asynchronously; the stored content is
        a candidate until content review passes, and the served content does not change while the update is in flight.
        The service rejects the request with ConflictException while lastTransitionStatus is CREATING or UPDATING.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction to update.
            body: The request body.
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
            self._with_raw_response.update_retrieval_instruction(
                retrieval_instruction_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RetrievalinstructionsWithRawResponse:
        return self._with_raw_response


class AsyncRetrievalinstructions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRetrievalinstructionsWithRawResponse(client, server, auth)

    async def create_retrieval_instruction(
        self,
        *,
        body: RetrievalinstructionsRequest | RetrievalinstructionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRetrievalInstructionResponse:
        """Creates a new retrieval instruction. The retrieval instruction is usable once its status becomes ACTIVE. Use
        GetRetrievalInstruction to check whether it is ready.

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
        return unwrap(
            await self._with_raw_response.create_retrieval_instruction(body=body, request_options=request_options)
        )

    async def delete_retrieval_instruction(
        self,
        retrieval_instruction_id: str,
        *,
        retrieval_instruction_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteRetrievalInstructionResponse:
        """Deletes a retrieval instruction or a single version of it. Omit retrievalInstructionVersion to delete the
        retrieval instruction itself; the service rejects that request with ConflictException while the retrieval
        instruction has versions or while lastTransitionStatus is CREATING or UPDATING. Specify
        retrievalInstructionVersion to delete only that version; the retrieval instruction and its other versions are
        unaffected.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction to delete.
            retrieval_instruction_version: The version to delete. Omit this field to delete the retrieval instruction
                itself, which you can do only when it has no versions; while any version exists the service rejects the
                request with ConflictException. You cannot delete DRAFT on its own; deleting the retrieval instruction
                removes it.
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
            await self._with_raw_response.delete_retrieval_instruction(
                retrieval_instruction_id,
                retrieval_instruction_version=retrieval_instruction_version,
                request_options=request_options,
            ),
        )

    async def get_retrieval_instruction(
        self,
        retrieval_instruction_id: str,
        *,
        retrieval_instruction_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRetrievalInstructionResponse:
        """Gets a retrieval instruction. Also used to poll the terminal reporting of an asynchronous create or update.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction to get.
            retrieval_instruction_version: The version to return: a version number, or DRAFT for the retrieval
                instruction's current reviewed content. When omitted, DRAFT is used. This default is permanent: omitting
                retrievalInstructionVersion will never resolve to a numbered version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_retrieval_instruction(
                retrieval_instruction_id,
                retrieval_instruction_version=retrieval_instruction_version,
                request_options=request_options,
            ),
        )

    async def list_retrieval_instructions(
        self,
        *,
        status: StatusListRetrievalInstructionsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRetrievalInstructionsResponse:
        """Lists the retrieval instructions in the caller's account. Results are paginated. Use the nextToken parameter
        to retrieve additional results.

        Args:
            status: Return only instructions with this availability status.
            max_results: The maximum number of results to return in a single page. The effective upper bound is enforced
                service-side.
            next_token: The pagination token from a previous ListRetrievalInstructions response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_retrieval_instructions(
                status=status, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_retrieval_instruction(
        self,
        retrieval_instruction_id: str,
        *,
        body: (
            RetrievalinstructionsRequestUpdateRetrievalInstruction
            | RetrievalinstructionsRequestUpdateRetrievalInstructionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRetrievalInstructionResponse:
        """Updates the content of a retrieval instruction. The update is processed asynchronously; the stored content is
        a candidate until content review passes, and the served content does not change while the update is in flight.
        The service rejects the request with ConflictException while lastTransitionStatus is CREATING or UPDATING.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction to update.
            body: The request body.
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
            await self._with_raw_response.update_retrieval_instruction(
                retrieval_instruction_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRetrievalinstructionsWithRawResponse:
        return self._with_raw_response


class RetrievalinstructionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_retrieval_instruction(
        self,
        *,
        body: RetrievalinstructionsRequest | RetrievalinstructionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRetrievalInstructionResponse, CreateRetrievalInstructionErrorBody]:
        """Creates a new retrieval instruction. The retrieval instruction is usable once its status becomes ACTIVE. Use
        GetRetrievalInstruction to check whether it is ready.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/retrievalinstructions/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RetrievalinstructionsRequest | RetrievalinstructionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRetrievalInstructionResponse],
            error_mapper=create_retrieval_instruction_error_mapper,
            request_options=request_options,
        )

    def delete_retrieval_instruction(
        self,
        retrieval_instruction_id: str,
        *,
        retrieval_instruction_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteRetrievalInstructionResponse, DeleteRetrievalInstructionErrorBody]:
        """Deletes a retrieval instruction or a single version of it. Omit retrievalInstructionVersion to delete the
        retrieval instruction itself; the service rejects that request with ConflictException while the retrieval
        instruction has versions or while lastTransitionStatus is CREATING or UPDATING. Specify
        retrievalInstructionVersion to delete only that version; the retrieval instruction and its other versions are
        unaffected.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction to delete.
            retrieval_instruction_version: The version to delete. Omit this field to delete the retrieval instruction
                itself, which you can do only when it has no versions; while any version exists the service rejects the
                request with ConflictException. You cannot delete DRAFT on its own; deleting the retrieval instruction
                removes it.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/retrievalinstructions/{retrievalInstructionId}"
            ),
            path_params=[param[str]("retrievalInstructionId", retrieval_instruction_id)],
            query_params=[param[str | None]("retrievalInstructionVersion", retrieval_instruction_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteRetrievalInstructionResponse],
            error_mapper=delete_retrieval_instruction_error_mapper,
            request_options=request_options,
        )

    def get_retrieval_instruction(
        self,
        retrieval_instruction_id: str,
        *,
        retrieval_instruction_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRetrievalInstructionResponse, GetRetrievalInstructionErrorBody]:
        """Gets a retrieval instruction. Also used to poll the terminal reporting of an asynchronous create or update.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction to get.
            retrieval_instruction_version: The version to return: a version number, or DRAFT for the retrieval
                instruction's current reviewed content. When omitted, DRAFT is used. This default is permanent: omitting
                retrievalInstructionVersion will never resolve to a numbered version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/retrievalinstructions/{retrievalInstructionId}"
            ),
            path_params=[param[str]("retrievalInstructionId", retrieval_instruction_id)],
            query_params=[param[str | None]("retrievalInstructionVersion", retrieval_instruction_version)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRetrievalInstructionResponse],
            error_mapper=get_retrieval_instruction_error_mapper,
            request_options=request_options,
        )

    def list_retrieval_instructions(
        self,
        *,
        status: StatusListRetrievalInstructionsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRetrievalInstructionsResponse, ListRetrievalInstructionsErrorBody]:
        """Lists the retrieval instructions in the caller's account. Results are paginated. Use the nextToken parameter
        to retrieve additional results.

        Args:
            status: Return only instructions with this availability status.
            max_results: The maximum number of results to return in a single page. The effective upper bound is enforced
                service-side.
            next_token: The pagination token from a previous ListRetrievalInstructions response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/retrievalinstructions/"),
            query_params=[
                param[StatusListRetrievalInstructionsOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRetrievalInstructionsResponse],
            error_mapper=list_retrieval_instructions_error_mapper,
            request_options=request_options,
        )

    def update_retrieval_instruction(
        self,
        retrieval_instruction_id: str,
        *,
        body: (
            RetrievalinstructionsRequestUpdateRetrievalInstruction
            | RetrievalinstructionsRequestUpdateRetrievalInstructionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRetrievalInstructionResponse, UpdateRetrievalInstructionErrorBody]:
        """Updates the content of a retrieval instruction. The update is processed asynchronously; the stored content is
        a candidate until content review passes, and the served content does not change while the update is in flight.
        The service rejects the request with ConflictException while lastTransitionStatus is CREATING or UPDATING.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/retrievalinstructions/{retrievalInstructionId}"
            ),
            path_params=[param[str]("retrievalInstructionId", retrieval_instruction_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RetrievalinstructionsRequestUpdateRetrievalInstruction
                    | RetrievalinstructionsRequestUpdateRetrievalInstructionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRetrievalInstructionResponse],
            error_mapper=update_retrieval_instruction_error_mapper,
            request_options=request_options,
        )


class AsyncRetrievalinstructionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_retrieval_instruction(
        self,
        *,
        body: RetrievalinstructionsRequest | RetrievalinstructionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRetrievalInstructionResponse, CreateRetrievalInstructionErrorBody]:
        """Creates a new retrieval instruction. The retrieval instruction is usable once its status becomes ACTIVE. Use
        GetRetrievalInstruction to check whether it is ready.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/retrievalinstructions/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RetrievalinstructionsRequest | RetrievalinstructionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRetrievalInstructionResponse],
            error_mapper=create_retrieval_instruction_error_mapper,
            request_options=request_options,
        )

    async def delete_retrieval_instruction(
        self,
        retrieval_instruction_id: str,
        *,
        retrieval_instruction_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteRetrievalInstructionResponse, DeleteRetrievalInstructionErrorBody]:
        """Deletes a retrieval instruction or a single version of it. Omit retrievalInstructionVersion to delete the
        retrieval instruction itself; the service rejects that request with ConflictException while the retrieval
        instruction has versions or while lastTransitionStatus is CREATING or UPDATING. Specify
        retrievalInstructionVersion to delete only that version; the retrieval instruction and its other versions are
        unaffected.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction to delete.
            retrieval_instruction_version: The version to delete. Omit this field to delete the retrieval instruction
                itself, which you can do only when it has no versions; while any version exists the service rejects the
                request with ConflictException. You cannot delete DRAFT on its own; deleting the retrieval instruction
                removes it.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/retrievalinstructions/{retrievalInstructionId}"
            ),
            path_params=[param[str]("retrievalInstructionId", retrieval_instruction_id)],
            query_params=[param[str | None]("retrievalInstructionVersion", retrieval_instruction_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteRetrievalInstructionResponse],
            error_mapper=delete_retrieval_instruction_error_mapper,
            request_options=request_options,
        )

    async def get_retrieval_instruction(
        self,
        retrieval_instruction_id: str,
        *,
        retrieval_instruction_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRetrievalInstructionResponse, GetRetrievalInstructionErrorBody]:
        """Gets a retrieval instruction. Also used to poll the terminal reporting of an asynchronous create or update.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction to get.
            retrieval_instruction_version: The version to return: a version number, or DRAFT for the retrieval
                instruction's current reviewed content. When omitted, DRAFT is used. This default is permanent: omitting
                retrievalInstructionVersion will never resolve to a numbered version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/retrievalinstructions/{retrievalInstructionId}"
            ),
            path_params=[param[str]("retrievalInstructionId", retrieval_instruction_id)],
            query_params=[param[str | None]("retrievalInstructionVersion", retrieval_instruction_version)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRetrievalInstructionResponse],
            error_mapper=get_retrieval_instruction_error_mapper,
            request_options=request_options,
        )

    async def list_retrieval_instructions(
        self,
        *,
        status: StatusListRetrievalInstructionsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRetrievalInstructionsResponse, ListRetrievalInstructionsErrorBody]:
        """Lists the retrieval instructions in the caller's account. Results are paginated. Use the nextToken parameter
        to retrieve additional results.

        Args:
            status: Return only instructions with this availability status.
            max_results: The maximum number of results to return in a single page. The effective upper bound is enforced
                service-side.
            next_token: The pagination token from a previous ListRetrievalInstructions response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/retrievalinstructions/"),
            query_params=[
                param[StatusListRetrievalInstructionsOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRetrievalInstructionsResponse],
            error_mapper=list_retrieval_instructions_error_mapper,
            request_options=request_options,
        )

    async def update_retrieval_instruction(
        self,
        retrieval_instruction_id: str,
        *,
        body: (
            RetrievalinstructionsRequestUpdateRetrievalInstruction
            | RetrievalinstructionsRequestUpdateRetrievalInstructionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRetrievalInstructionResponse, UpdateRetrievalInstructionErrorBody]:
        """Updates the content of a retrieval instruction. The update is processed asynchronously; the stored content is
        a candidate until content review passes, and the served content does not change while the update is in flight.
        The service rejects the request with ConflictException while lastTransitionStatus is CREATING or UPDATING.

        Args:
            retrieval_instruction_id: The identifier of the retrieval instruction to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/retrievalinstructions/{retrievalInstructionId}"
            ),
            path_params=[param[str]("retrievalInstructionId", retrieval_instruction_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RetrievalinstructionsRequestUpdateRetrievalInstruction
                    | RetrievalinstructionsRequestUpdateRetrievalInstructionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRetrievalInstructionResponse],
            error_mapper=update_retrieval_instruction_error_mapper,
            request_options=request_options,
        )
