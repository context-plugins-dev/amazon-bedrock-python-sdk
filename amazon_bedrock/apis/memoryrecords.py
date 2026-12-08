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
from ..errors.batch_create_memory_records_error import (
    BatchCreateMemoryRecordsErrorBody,
    batch_create_memory_records_error_mapper,
)
from ..errors.batch_delete_memory_records_error import (
    BatchDeleteMemoryRecordsErrorBody,
    batch_delete_memory_records_error_mapper,
)
from ..errors.batch_update_memory_records_error import (
    BatchUpdateMemoryRecordsErrorBody,
    batch_update_memory_records_error_mapper,
)
from ..errors.delete_memory_record_error import DeleteMemoryRecordErrorBody, delete_memory_record_error_mapper
from ..errors.get_memory_record_error import GetMemoryRecordErrorBody, get_memory_record_error_mapper
from ..errors.list_memory_records_error import ListMemoryRecordsErrorBody, list_memory_records_error_mapper
from ..models.batch_create_memory_records_output import BatchCreateMemoryRecordsOutput
from ..models.batch_delete_memory_records_output import BatchDeleteMemoryRecordsOutput
from ..models.batch_update_memory_records_output import BatchUpdateMemoryRecordsOutput
from ..models.delete_memory_record_output import DeleteMemoryRecordOutput
from ..models.get_memory_record_output import GetMemoryRecordOutput
from ..models.list_memory_records_output import ListMemoryRecordsOutput
from ..models.memories_memory_records_batch_create_request import (
    MemoriesMemoryRecordsBatchCreateRequest,
    MemoriesMemoryRecordsBatchCreateRequestDict,
)
from ..models.memories_memory_records_batch_delete_request import (
    MemoriesMemoryRecordsBatchDeleteRequest,
    MemoriesMemoryRecordsBatchDeleteRequestDict,
)
from ..models.memories_memory_records_batch_update_request import (
    MemoriesMemoryRecordsBatchUpdateRequest,
    MemoriesMemoryRecordsBatchUpdateRequestDict,
)
from ..models.memories_memory_records_request import MemoriesMemoryRecordsRequest, MemoriesMemoryRecordsRequestDict
from ..server.server import Server


class Memoryrecords:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MemoryrecordsWithRawResponse(client, server, auth)

    def batch_create_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesMemoryRecordsBatchCreateRequest | MemoriesMemoryRecordsBatchCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchCreateMemoryRecordsOutput:
        """Creates multiple memory records in a single batch operation for the specified memory with custom content.

        Args:
            memory_id: The unique ID of the memory resource where records will be created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceException ServiceQuotaExceededException
                ThrottledException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_create_memory_records(memory_id, body=body, request_options=request_options)
        )

    def batch_delete_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesMemoryRecordsBatchDeleteRequest | MemoriesMemoryRecordsBatchDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDeleteMemoryRecordsOutput:
        """Deletes multiple memory records in a single batch operation from the specified memory.

        Args:
            memory_id: The unique ID of the memory resource where records will be deleted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceException ServiceQuotaExceededException
                ThrottledException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_delete_memory_records(memory_id, body=body, request_options=request_options)
        )

    def batch_update_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesMemoryRecordsBatchUpdateRequest | MemoriesMemoryRecordsBatchUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchUpdateMemoryRecordsOutput:
        """Updates multiple memory records with custom content in a single batch operation within the specified memory.

        Args:
            memory_id: The unique ID of the memory resource where records will be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceException ServiceQuotaExceededException
                ThrottledException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_update_memory_records(memory_id, body=body, request_options=request_options)
        )

    def delete_memory_record(
        self,
        memory_id: str,
        memory_record_id: str,
        *,
        namespace: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteMemoryRecordOutput:
        """Deletes a memory record from an AgentCore Memory resource. When you delete a memory record, it is permanently
        removed. To use this operation, you must have the bedrock-agentcore:DeleteMemoryRecord permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource from which to delete the memory record.
            memory_record_id: The identifier of the memory record to delete.
            namespace: The namespace of the memory record to delete. This value is used for IAM condition key
                authorization.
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
            self._with_raw_response.delete_memory_record(
                memory_id, memory_record_id, namespace=namespace, request_options=request_options
            ),
        )

    def get_memory_record(
        self,
        memory_id: str,
        memory_record_id: str,
        *,
        namespace: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMemoryRecordOutput:
        """Retrieves a specific memory record from an AgentCore Memory resource. To use this operation, you must have
        the bedrock-agentcore:GetMemoryRecord permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource containing the memory record.
            memory_record_id: The identifier of the memory record to retrieve.
            namespace: The namespace of the memory record to retrieve. This value is used for IAM condition key
                authorization.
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
            self._with_raw_response.get_memory_record(
                memory_id, memory_record_id, namespace=namespace, request_options=request_options
            ),
        )

    def list_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesMemoryRecordsRequest | MemoriesMemoryRecordsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMemoryRecordsOutput:
        """Lists memory records in an AgentCore Memory resource based on specified criteria. We recommend using
        pagination to ensure that the operation returns quickly and successfully. To use this operation, you must have
        the bedrock-agentcore:ListMemoryRecords permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource for which to list memory records.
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
            self._with_raw_response.list_memory_records(memory_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> MemoryrecordsWithRawResponse:
        return self._with_raw_response


class AsyncMemoryrecords:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMemoryrecordsWithRawResponse(client, server, auth)

    async def batch_create_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesMemoryRecordsBatchCreateRequest | MemoriesMemoryRecordsBatchCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchCreateMemoryRecordsOutput:
        """Creates multiple memory records in a single batch operation for the specified memory with custom content.

        Args:
            memory_id: The unique ID of the memory resource where records will be created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceException ServiceQuotaExceededException
                ThrottledException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_create_memory_records(
                memory_id, body=body, request_options=request_options
            ),
        )

    async def batch_delete_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesMemoryRecordsBatchDeleteRequest | MemoriesMemoryRecordsBatchDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDeleteMemoryRecordsOutput:
        """Deletes multiple memory records in a single batch operation from the specified memory.

        Args:
            memory_id: The unique ID of the memory resource where records will be deleted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceException ServiceQuotaExceededException
                ThrottledException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_delete_memory_records(
                memory_id, body=body, request_options=request_options
            ),
        )

    async def batch_update_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesMemoryRecordsBatchUpdateRequest | MemoriesMemoryRecordsBatchUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchUpdateMemoryRecordsOutput:
        """Updates multiple memory records with custom content in a single batch operation within the specified memory.

        Args:
            memory_id: The unique ID of the memory resource where records will be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceException ServiceQuotaExceededException
                ThrottledException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_update_memory_records(
                memory_id, body=body, request_options=request_options
            ),
        )

    async def delete_memory_record(
        self,
        memory_id: str,
        memory_record_id: str,
        *,
        namespace: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteMemoryRecordOutput:
        """Deletes a memory record from an AgentCore Memory resource. When you delete a memory record, it is permanently
        removed. To use this operation, you must have the bedrock-agentcore:DeleteMemoryRecord permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource from which to delete the memory record.
            memory_record_id: The identifier of the memory record to delete.
            namespace: The namespace of the memory record to delete. This value is used for IAM condition key
                authorization.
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
            await self._with_raw_response.delete_memory_record(
                memory_id, memory_record_id, namespace=namespace, request_options=request_options
            ),
        )

    async def get_memory_record(
        self,
        memory_id: str,
        memory_record_id: str,
        *,
        namespace: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMemoryRecordOutput:
        """Retrieves a specific memory record from an AgentCore Memory resource. To use this operation, you must have
        the bedrock-agentcore:GetMemoryRecord permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource containing the memory record.
            memory_record_id: The identifier of the memory record to retrieve.
            namespace: The namespace of the memory record to retrieve. This value is used for IAM condition key
                authorization.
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
            await self._with_raw_response.get_memory_record(
                memory_id, memory_record_id, namespace=namespace, request_options=request_options
            ),
        )

    async def list_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesMemoryRecordsRequest | MemoriesMemoryRecordsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMemoryRecordsOutput:
        """Lists memory records in an AgentCore Memory resource based on specified criteria. We recommend using
        pagination to ensure that the operation returns quickly and successfully. To use this operation, you must have
        the bedrock-agentcore:ListMemoryRecords permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource for which to list memory records.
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
            await self._with_raw_response.list_memory_records(memory_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncMemoryrecordsWithRawResponse:
        return self._with_raw_response


class MemoryrecordsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_create_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesMemoryRecordsBatchCreateRequest | MemoriesMemoryRecordsBatchCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchCreateMemoryRecordsOutput, BatchCreateMemoryRecordsErrorBody]:
        """Creates multiple memory records in a single batch operation for the specified memory with custom content.

        Args:
            memory_id: The unique ID of the memory resource where records will be created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/memoryRecords/batchCreate"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MemoriesMemoryRecordsBatchCreateRequest | MemoriesMemoryRecordsBatchCreateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchCreateMemoryRecordsOutput],
            error_mapper=batch_create_memory_records_error_mapper,
            request_options=request_options,
        )

    def batch_delete_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesMemoryRecordsBatchDeleteRequest | MemoriesMemoryRecordsBatchDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteMemoryRecordsOutput, BatchDeleteMemoryRecordsErrorBody]:
        """Deletes multiple memory records in a single batch operation from the specified memory.

        Args:
            memory_id: The unique ID of the memory resource where records will be deleted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/memoryRecords/batchDelete"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MemoriesMemoryRecordsBatchDeleteRequest | MemoriesMemoryRecordsBatchDeleteRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDeleteMemoryRecordsOutput],
            error_mapper=batch_delete_memory_records_error_mapper,
            request_options=request_options,
        )

    def batch_update_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesMemoryRecordsBatchUpdateRequest | MemoriesMemoryRecordsBatchUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateMemoryRecordsOutput, BatchUpdateMemoryRecordsErrorBody]:
        """Updates multiple memory records with custom content in a single batch operation within the specified memory.

        Args:
            memory_id: The unique ID of the memory resource where records will be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/memoryRecords/batchUpdate"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MemoriesMemoryRecordsBatchUpdateRequest | MemoriesMemoryRecordsBatchUpdateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchUpdateMemoryRecordsOutput],
            error_mapper=batch_update_memory_records_error_mapper,
            request_options=request_options,
        )

    def delete_memory_record(
        self,
        memory_id: str,
        memory_record_id: str,
        *,
        namespace: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteMemoryRecordOutput, DeleteMemoryRecordErrorBody]:
        """Deletes a memory record from an AgentCore Memory resource. When you delete a memory record, it is permanently
        removed. To use this operation, you must have the bedrock-agentcore:DeleteMemoryRecord permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource from which to delete the memory record.
            memory_record_id: The identifier of the memory record to delete.
            namespace: The namespace of the memory record to delete. This value is used for IAM condition key
                authorization.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/memories/{memoryId}/memoryRecords/{memoryRecordId}"),
            path_params=[param[str]("memoryId", memory_id), param[str]("memoryRecordId", memory_record_id)],
            query_params=[param[str | None]("namespace", namespace)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteMemoryRecordOutput],
            error_mapper=delete_memory_record_error_mapper,
            request_options=request_options,
        )

    def get_memory_record(
        self,
        memory_id: str,
        memory_record_id: str,
        *,
        namespace: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMemoryRecordOutput, GetMemoryRecordErrorBody]:
        """Retrieves a specific memory record from an AgentCore Memory resource. To use this operation, you must have
        the bedrock-agentcore:GetMemoryRecord permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource containing the memory record.
            memory_record_id: The identifier of the memory record to retrieve.
            namespace: The namespace of the memory record to retrieve. This value is used for IAM condition key
                authorization.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memories/{memoryId}/memoryRecord/{memoryRecordId}"),
            path_params=[param[str]("memoryId", memory_id), param[str]("memoryRecordId", memory_record_id)],
            query_params=[param[str | None]("namespace", namespace)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMemoryRecordOutput],
            error_mapper=get_memory_record_error_mapper,
            request_options=request_options,
        )

    def list_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesMemoryRecordsRequest | MemoriesMemoryRecordsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMemoryRecordsOutput, ListMemoryRecordsErrorBody]:
        """Lists memory records in an AgentCore Memory resource based on specified criteria. We recommend using
        pagination to ensure that the operation returns quickly and successfully. To use this operation, you must have
        the bedrock-agentcore:ListMemoryRecords permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource for which to list memory records.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/memoryRecords"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesMemoryRecordsRequest | MemoriesMemoryRecordsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMemoryRecordsOutput],
            error_mapper=list_memory_records_error_mapper,
            request_options=request_options,
        )


class AsyncMemoryrecordsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_create_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesMemoryRecordsBatchCreateRequest | MemoriesMemoryRecordsBatchCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchCreateMemoryRecordsOutput, BatchCreateMemoryRecordsErrorBody]:
        """Creates multiple memory records in a single batch operation for the specified memory with custom content.

        Args:
            memory_id: The unique ID of the memory resource where records will be created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/memoryRecords/batchCreate"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MemoriesMemoryRecordsBatchCreateRequest | MemoriesMemoryRecordsBatchCreateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchCreateMemoryRecordsOutput],
            error_mapper=batch_create_memory_records_error_mapper,
            request_options=request_options,
        )

    async def batch_delete_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesMemoryRecordsBatchDeleteRequest | MemoriesMemoryRecordsBatchDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteMemoryRecordsOutput, BatchDeleteMemoryRecordsErrorBody]:
        """Deletes multiple memory records in a single batch operation from the specified memory.

        Args:
            memory_id: The unique ID of the memory resource where records will be deleted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/memoryRecords/batchDelete"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MemoriesMemoryRecordsBatchDeleteRequest | MemoriesMemoryRecordsBatchDeleteRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDeleteMemoryRecordsOutput],
            error_mapper=batch_delete_memory_records_error_mapper,
            request_options=request_options,
        )

    async def batch_update_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesMemoryRecordsBatchUpdateRequest | MemoriesMemoryRecordsBatchUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateMemoryRecordsOutput, BatchUpdateMemoryRecordsErrorBody]:
        """Updates multiple memory records with custom content in a single batch operation within the specified memory.

        Args:
            memory_id: The unique ID of the memory resource where records will be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/memoryRecords/batchUpdate"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MemoriesMemoryRecordsBatchUpdateRequest | MemoriesMemoryRecordsBatchUpdateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchUpdateMemoryRecordsOutput],
            error_mapper=batch_update_memory_records_error_mapper,
            request_options=request_options,
        )

    async def delete_memory_record(
        self,
        memory_id: str,
        memory_record_id: str,
        *,
        namespace: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteMemoryRecordOutput, DeleteMemoryRecordErrorBody]:
        """Deletes a memory record from an AgentCore Memory resource. When you delete a memory record, it is permanently
        removed. To use this operation, you must have the bedrock-agentcore:DeleteMemoryRecord permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource from which to delete the memory record.
            memory_record_id: The identifier of the memory record to delete.
            namespace: The namespace of the memory record to delete. This value is used for IAM condition key
                authorization.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/memories/{memoryId}/memoryRecords/{memoryRecordId}"),
            path_params=[param[str]("memoryId", memory_id), param[str]("memoryRecordId", memory_record_id)],
            query_params=[param[str | None]("namespace", namespace)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteMemoryRecordOutput],
            error_mapper=delete_memory_record_error_mapper,
            request_options=request_options,
        )

    async def get_memory_record(
        self,
        memory_id: str,
        memory_record_id: str,
        *,
        namespace: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMemoryRecordOutput, GetMemoryRecordErrorBody]:
        """Retrieves a specific memory record from an AgentCore Memory resource. To use this operation, you must have
        the bedrock-agentcore:GetMemoryRecord permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource containing the memory record.
            memory_record_id: The identifier of the memory record to retrieve.
            namespace: The namespace of the memory record to retrieve. This value is used for IAM condition key
                authorization.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memories/{memoryId}/memoryRecord/{memoryRecordId}"),
            path_params=[param[str]("memoryId", memory_id), param[str]("memoryRecordId", memory_record_id)],
            query_params=[param[str | None]("namespace", namespace)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMemoryRecordOutput],
            error_mapper=get_memory_record_error_mapper,
            request_options=request_options,
        )

    async def list_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesMemoryRecordsRequest | MemoriesMemoryRecordsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMemoryRecordsOutput, ListMemoryRecordsErrorBody]:
        """Lists memory records in an AgentCore Memory resource based on specified criteria. We recommend using
        pagination to ensure that the operation returns quickly and successfully. To use this operation, you must have
        the bedrock-agentcore:ListMemoryRecords permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource for which to list memory records.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/memoryRecords"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesMemoryRecordsRequest | MemoriesMemoryRecordsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMemoryRecordsOutput],
            error_mapper=list_memory_records_error_mapper,
            request_options=request_options,
        )
