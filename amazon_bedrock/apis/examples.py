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
from ..errors.add_dataset_examples_error import AddDatasetExamplesErrorBody, add_dataset_examples_error_mapper
from ..errors.delete_dataset_examples_error import DeleteDatasetExamplesErrorBody, delete_dataset_examples_error_mapper
from ..errors.list_dataset_examples_error import ListDatasetExamplesErrorBody, list_dataset_examples_error_mapper
from ..errors.update_dataset_examples_error import UpdateDatasetExamplesErrorBody, update_dataset_examples_error_mapper
from ..models.add_dataset_examples_response import AddDatasetExamplesResponse
from ..models.datasets_examples_add_request import DatasetsExamplesAddRequest, DatasetsExamplesAddRequestDict
from ..models.datasets_examples_delete_request import DatasetsExamplesDeleteRequest, DatasetsExamplesDeleteRequestDict
from ..models.datasets_examples_update_request import DatasetsExamplesUpdateRequest, DatasetsExamplesUpdateRequestDict
from ..models.delete_dataset_examples_response import DeleteDatasetExamplesResponse
from ..models.list_dataset_examples_response import ListDatasetExamplesResponse
from ..models.update_dataset_examples_response import UpdateDatasetExamplesResponse
from ..server.server import Server


class Examples:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ExamplesWithRawResponse(client, server, auth)

    def add_dataset_examples(
        self,
        dataset_id: str,
        *,
        body: DatasetsExamplesAddRequest | DatasetsExamplesAddRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AddDatasetExamplesResponse:
        """Adds examples to the dataset's DRAFT. All examples are validated against the dataset's schema type before any
        writes occur. If any example fails validation, the entire batch is rejected (all-or-nothing semantics).

        Args:
            dataset_id: The unique identifier of the dataset to add examples to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.add_dataset_examples(dataset_id, body=body, request_options=request_options)
        )

    def delete_dataset_examples(
        self,
        dataset_id: str,
        *,
        body: DatasetsExamplesDeleteRequest | DatasetsExamplesDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteDatasetExamplesResponse:
        """Deletes specific examples by ID from DRAFT. All example IDs are validated before any deletes occur. If any ID
        does not exist in DRAFT, the entire batch is rejected (all-or-nothing semantics).

        Args:
            dataset_id: The unique identifier of the dataset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_dataset_examples(dataset_id, body=body, request_options=request_options)
        )

    def list_dataset_examples(
        self,
        dataset_id: str,
        *,
        dataset_version: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDatasetExamplesResponse:
        """Returns paginated examples from the dataset. The server embeds the resolved version in the pagination token.
        Once pagination begins, all subsequent pages are pinned to that version regardless of concurrent mutations.

        Args:
            dataset_id: The unique identifier of the dataset.
            dataset_version: Version to paginate: "DRAFT" or a version number. Defaults to DRAFT if absent. Only used on
                the first request; for subsequent pages, the version is extracted from the pagination token.
            max_results: Maximum number of examples to return per page.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_dataset_examples(
                dataset_id,
                dataset_version=dataset_version,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_dataset_examples(
        self,
        dataset_id: str,
        *,
        body: DatasetsExamplesUpdateRequest | DatasetsExamplesUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDatasetExamplesResponse:
        """Updates multiple existing examples in-place on DRAFT. All examples are validated against the dataset's schema
        type before any writes occur. If any example fails validation, the entire batch is rejected (all-or-nothing
        semantics).

        Args:
            dataset_id: The unique identifier of the dataset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_dataset_examples(dataset_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ExamplesWithRawResponse:
        return self._with_raw_response


class AsyncExamples:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncExamplesWithRawResponse(client, server, auth)

    async def add_dataset_examples(
        self,
        dataset_id: str,
        *,
        body: DatasetsExamplesAddRequest | DatasetsExamplesAddRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AddDatasetExamplesResponse:
        """Adds examples to the dataset's DRAFT. All examples are validated against the dataset's schema type before any
        writes occur. If any example fails validation, the entire batch is rejected (all-or-nothing semantics).

        Args:
            dataset_id: The unique identifier of the dataset to add examples to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.add_dataset_examples(dataset_id, body=body, request_options=request_options)
        )

    async def delete_dataset_examples(
        self,
        dataset_id: str,
        *,
        body: DatasetsExamplesDeleteRequest | DatasetsExamplesDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteDatasetExamplesResponse:
        """Deletes specific examples by ID from DRAFT. All example IDs are validated before any deletes occur. If any ID
        does not exist in DRAFT, the entire batch is rejected (all-or-nothing semantics).

        Args:
            dataset_id: The unique identifier of the dataset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_dataset_examples(
                dataset_id, body=body, request_options=request_options
            ),
        )

    async def list_dataset_examples(
        self,
        dataset_id: str,
        *,
        dataset_version: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDatasetExamplesResponse:
        """Returns paginated examples from the dataset. The server embeds the resolved version in the pagination token.
        Once pagination begins, all subsequent pages are pinned to that version regardless of concurrent mutations.

        Args:
            dataset_id: The unique identifier of the dataset.
            dataset_version: Version to paginate: "DRAFT" or a version number. Defaults to DRAFT if absent. Only used on
                the first request; for subsequent pages, the version is extracted from the pagination token.
            max_results: Maximum number of examples to return per page.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_dataset_examples(
                dataset_id,
                dataset_version=dataset_version,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_dataset_examples(
        self,
        dataset_id: str,
        *,
        body: DatasetsExamplesUpdateRequest | DatasetsExamplesUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDatasetExamplesResponse:
        """Updates multiple existing examples in-place on DRAFT. All examples are validated against the dataset's schema
        type before any writes occur. If any example fails validation, the entire batch is rejected (all-or-nothing
        semantics).

        Args:
            dataset_id: The unique identifier of the dataset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_dataset_examples(
                dataset_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncExamplesWithRawResponse:
        return self._with_raw_response


class ExamplesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_dataset_examples(
        self,
        dataset_id: str,
        *,
        body: DatasetsExamplesAddRequest | DatasetsExamplesAddRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AddDatasetExamplesResponse, AddDatasetExamplesErrorBody]:
        """Adds examples to the dataset's DRAFT. All examples are validated against the dataset's schema type before any
        writes occur. If any example fails validation, the entire batch is rejected (all-or-nothing semantics).

        Args:
            dataset_id: The unique identifier of the dataset to add examples to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets/{datasetId}/examples/add"),
            path_params=[param[str]("datasetId", dataset_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasetsExamplesAddRequest | DatasetsExamplesAddRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AddDatasetExamplesResponse],
            error_mapper=add_dataset_examples_error_mapper,
            request_options=request_options,
        )

    def delete_dataset_examples(
        self,
        dataset_id: str,
        *,
        body: DatasetsExamplesDeleteRequest | DatasetsExamplesDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDatasetExamplesResponse, DeleteDatasetExamplesErrorBody]:
        """Deletes specific examples by ID from DRAFT. All example IDs are validated before any deletes occur. If any ID
        does not exist in DRAFT, the entire batch is rejected (all-or-nothing semantics).

        Args:
            dataset_id: The unique identifier of the dataset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/datasets/{datasetId}/examples/delete"
            ),
            path_params=[param[str]("datasetId", dataset_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasetsExamplesDeleteRequest | DatasetsExamplesDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDatasetExamplesResponse],
            error_mapper=delete_dataset_examples_error_mapper,
            request_options=request_options,
        )

    def list_dataset_examples(
        self,
        dataset_id: str,
        *,
        dataset_version: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDatasetExamplesResponse, ListDatasetExamplesErrorBody]:
        """Returns paginated examples from the dataset. The server embeds the resolved version in the pagination token.
        Once pagination begins, all subsequent pages are pinned to that version regardless of concurrent mutations.

        Args:
            dataset_id: The unique identifier of the dataset.
            dataset_version: Version to paginate: "DRAFT" or a version number. Defaults to DRAFT if absent. Only used on
                the first request; for subsequent pages, the version is extracted from the pagination token.
            max_results: Maximum number of examples to return per page.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets/{datasetId}/examples"),
            path_params=[param[str]("datasetId", dataset_id)],
            query_params=[
                param[str | None]("datasetVersion", dataset_version),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDatasetExamplesResponse],
            error_mapper=list_dataset_examples_error_mapper,
            request_options=request_options,
        )

    def update_dataset_examples(
        self,
        dataset_id: str,
        *,
        body: DatasetsExamplesUpdateRequest | DatasetsExamplesUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDatasetExamplesResponse, UpdateDatasetExamplesErrorBody]:
        """Updates multiple existing examples in-place on DRAFT. All examples are validated against the dataset's schema
        type before any writes occur. If any example fails validation, the entire batch is rejected (all-or-nothing
        semantics).

        Args:
            dataset_id: The unique identifier of the dataset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/datasets/{datasetId}/examples/update"
            ),
            path_params=[param[str]("datasetId", dataset_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasetsExamplesUpdateRequest | DatasetsExamplesUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDatasetExamplesResponse],
            error_mapper=update_dataset_examples_error_mapper,
            request_options=request_options,
        )


class AsyncExamplesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_dataset_examples(
        self,
        dataset_id: str,
        *,
        body: DatasetsExamplesAddRequest | DatasetsExamplesAddRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AddDatasetExamplesResponse, AddDatasetExamplesErrorBody]:
        """Adds examples to the dataset's DRAFT. All examples are validated against the dataset's schema type before any
        writes occur. If any example fails validation, the entire batch is rejected (all-or-nothing semantics).

        Args:
            dataset_id: The unique identifier of the dataset to add examples to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets/{datasetId}/examples/add"),
            path_params=[param[str]("datasetId", dataset_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasetsExamplesAddRequest | DatasetsExamplesAddRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AddDatasetExamplesResponse],
            error_mapper=add_dataset_examples_error_mapper,
            request_options=request_options,
        )

    async def delete_dataset_examples(
        self,
        dataset_id: str,
        *,
        body: DatasetsExamplesDeleteRequest | DatasetsExamplesDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDatasetExamplesResponse, DeleteDatasetExamplesErrorBody]:
        """Deletes specific examples by ID from DRAFT. All example IDs are validated before any deletes occur. If any ID
        does not exist in DRAFT, the entire batch is rejected (all-or-nothing semantics).

        Args:
            dataset_id: The unique identifier of the dataset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/datasets/{datasetId}/examples/delete"
            ),
            path_params=[param[str]("datasetId", dataset_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasetsExamplesDeleteRequest | DatasetsExamplesDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDatasetExamplesResponse],
            error_mapper=delete_dataset_examples_error_mapper,
            request_options=request_options,
        )

    async def list_dataset_examples(
        self,
        dataset_id: str,
        *,
        dataset_version: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDatasetExamplesResponse, ListDatasetExamplesErrorBody]:
        """Returns paginated examples from the dataset. The server embeds the resolved version in the pagination token.
        Once pagination begins, all subsequent pages are pinned to that version regardless of concurrent mutations.

        Args:
            dataset_id: The unique identifier of the dataset.
            dataset_version: Version to paginate: "DRAFT" or a version number. Defaults to DRAFT if absent. Only used on
                the first request; for subsequent pages, the version is extracted from the pagination token.
            max_results: Maximum number of examples to return per page.
            next_token: The token for the next page of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets/{datasetId}/examples"),
            path_params=[param[str]("datasetId", dataset_id)],
            query_params=[
                param[str | None]("datasetVersion", dataset_version),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDatasetExamplesResponse],
            error_mapper=list_dataset_examples_error_mapper,
            request_options=request_options,
        )

    async def update_dataset_examples(
        self,
        dataset_id: str,
        *,
        body: DatasetsExamplesUpdateRequest | DatasetsExamplesUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDatasetExamplesResponse, UpdateDatasetExamplesErrorBody]:
        """Updates multiple existing examples in-place on DRAFT. All examples are validated against the dataset's schema
        type before any writes occur. If any example fails validation, the entire batch is rejected (all-or-nothing
        semantics).

        Args:
            dataset_id: The unique identifier of the dataset.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/datasets/{datasetId}/examples/update"
            ),
            path_params=[param[str]("datasetId", dataset_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasetsExamplesUpdateRequest | DatasetsExamplesUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDatasetExamplesResponse],
            error_mapper=update_dataset_examples_error_mapper,
            request_options=request_options,
        )
