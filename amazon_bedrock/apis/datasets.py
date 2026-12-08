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
from ..errors.create_dataset_error import CreateDatasetErrorBody, create_dataset_error_mapper
from ..errors.delete_dataset_error import DeleteDatasetErrorBody, delete_dataset_error_mapper
from ..errors.get_dataset_error import GetDatasetErrorBody, get_dataset_error_mapper
from ..errors.list_datasets_error import ListDatasetsErrorBody, list_datasets_error_mapper
from ..errors.update_dataset_error import UpdateDatasetErrorBody, update_dataset_error_mapper
from ..models.create_dataset_response import CreateDatasetResponse
from ..models.datasets_request import DatasetsRequest, DatasetsRequestDict
from ..models.datasets_request_update_dataset import DatasetsRequestUpdateDataset, DatasetsRequestUpdateDatasetDict
from ..models.delete_dataset_response import DeleteDatasetResponse
from ..models.get_dataset_response import GetDatasetResponse
from ..models.list_datasets_response import ListDatasetsResponse
from ..models.update_dataset_response import UpdateDatasetResponse
from ..server.server import Server


class Datasets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DatasetsWithRawResponse(client, server, auth)

    def create_dataset(
        self,
        *,
        body: DatasetsRequest | DatasetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDatasetResponse:
        """Creates a new dataset resource asynchronously. Returns immediately with status CREATING. Poll GetDataset
        until status transitions to ACTIVE or CREATE_FAILED.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_dataset(body=body, request_options=request_options))

    def delete_dataset(
        self,
        dataset_id: str,
        *,
        dataset_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteDatasetResponse:
        """Deletes a dataset version or an entire dataset asynchronously. If datasetVersion is absent, deletes all
        versions and the dataset record itself. If provided, deletes only that specific version.

        Args:
            dataset_id: The unique identifier of the dataset to delete.
            dataset_version: Optional version to delete. If absent, deletes the entire dataset. If provided, deletes
                only that specific version.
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
            self._with_raw_response.delete_dataset(
                dataset_id, dataset_version=dataset_version, request_options=request_options
            ),
        )

    def get_dataset(
        self,
        dataset_id: str,
        *,
        dataset_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetDatasetResponse:
        """Retrieves dataset metadata. Use the datasetVersion query parameter to retrieve a specific version's metadata.
        If absent, defaults to DRAFT. For paginated example content, use ListDatasetExamples.

        Args:
            dataset_id: The unique identifier of the dataset to retrieve.
            dataset_version: Version to retrieve: "DRAFT" or a version number. Defaults to DRAFT if absent.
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
            self._with_raw_response.get_dataset(
                dataset_id, dataset_version=dataset_version, request_options=request_options
            ),
        )

    def list_datasets(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDatasetsResponse:
        """Lists all datasets in the caller's account, paginated.

        Args:
            next_token: The token for the next page of results.
            max_results: The maximum number of datasets to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_datasets(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_dataset(
        self,
        dataset_id: str,
        *,
        body: DatasetsRequestUpdateDataset | DatasetsRequestUpdateDatasetDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDatasetResponse:
        """Updates a dataset's metadata. Synchronous operation. Only provided fields are updated; omitted fields remain
        unchanged. To modify dataset content, use AddDatasetExamples, UpdateDatasetExamples, or DeleteDatasetExamples.

        Args:
            dataset_id: The unique identifier of the dataset to update.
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
        return unwrap(self._with_raw_response.update_dataset(dataset_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DatasetsWithRawResponse:
        return self._with_raw_response


class AsyncDatasets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDatasetsWithRawResponse(client, server, auth)

    async def create_dataset(
        self,
        *,
        body: DatasetsRequest | DatasetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDatasetResponse:
        """Creates a new dataset resource asynchronously. Returns immediately with status CREATING. Poll GetDataset
        until status transitions to ACTIVE or CREATE_FAILED.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_dataset(body=body, request_options=request_options))

    async def delete_dataset(
        self,
        dataset_id: str,
        *,
        dataset_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteDatasetResponse:
        """Deletes a dataset version or an entire dataset asynchronously. If datasetVersion is absent, deletes all
        versions and the dataset record itself. If provided, deletes only that specific version.

        Args:
            dataset_id: The unique identifier of the dataset to delete.
            dataset_version: Optional version to delete. If absent, deletes the entire dataset. If provided, deletes
                only that specific version.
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
            await self._with_raw_response.delete_dataset(
                dataset_id, dataset_version=dataset_version, request_options=request_options
            ),
        )

    async def get_dataset(
        self,
        dataset_id: str,
        *,
        dataset_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetDatasetResponse:
        """Retrieves dataset metadata. Use the datasetVersion query parameter to retrieve a specific version's metadata.
        If absent, defaults to DRAFT. For paginated example content, use ListDatasetExamples.

        Args:
            dataset_id: The unique identifier of the dataset to retrieve.
            dataset_version: Version to retrieve: "DRAFT" or a version number. Defaults to DRAFT if absent.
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
            await self._with_raw_response.get_dataset(
                dataset_id, dataset_version=dataset_version, request_options=request_options
            ),
        )

    async def list_datasets(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDatasetsResponse:
        """Lists all datasets in the caller's account, paginated.

        Args:
            next_token: The token for the next page of results.
            max_results: The maximum number of datasets to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_datasets(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_dataset(
        self,
        dataset_id: str,
        *,
        body: DatasetsRequestUpdateDataset | DatasetsRequestUpdateDatasetDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDatasetResponse:
        """Updates a dataset's metadata. Synchronous operation. Only provided fields are updated; omitted fields remain
        unchanged. To modify dataset content, use AddDatasetExamples, UpdateDatasetExamples, or DeleteDatasetExamples.

        Args:
            dataset_id: The unique identifier of the dataset to update.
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
            await self._with_raw_response.update_dataset(dataset_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDatasetsWithRawResponse:
        return self._with_raw_response


class DatasetsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_dataset(
        self,
        *,
        body: DatasetsRequest | DatasetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDatasetResponse, CreateDatasetErrorBody]:
        """Creates a new dataset resource asynchronously. Returns immediately with status CREATING. Poll GetDataset
        until status transitions to ACTIVE or CREATE_FAILED.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasetsRequest | DatasetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDatasetResponse],
            error_mapper=create_dataset_error_mapper,
            request_options=request_options,
        )

    def delete_dataset(
        self,
        dataset_id: str,
        *,
        dataset_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDatasetResponse, DeleteDatasetErrorBody]:
        """Deletes a dataset version or an entire dataset asynchronously. If datasetVersion is absent, deletes all
        versions and the dataset record itself. If provided, deletes only that specific version.

        Args:
            dataset_id: The unique identifier of the dataset to delete.
            dataset_version: Optional version to delete. If absent, deletes the entire dataset. If provided, deletes
                only that specific version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets/{datasetId}"),
            path_params=[param[str]("datasetId", dataset_id)],
            query_params=[param[str | None]("datasetVersion", dataset_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDatasetResponse],
            error_mapper=delete_dataset_error_mapper,
            request_options=request_options,
        )

    def get_dataset(
        self,
        dataset_id: str,
        *,
        dataset_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDatasetResponse, GetDatasetErrorBody]:
        """Retrieves dataset metadata. Use the datasetVersion query parameter to retrieve a specific version's metadata.
        If absent, defaults to DRAFT. For paginated example content, use ListDatasetExamples.

        Args:
            dataset_id: The unique identifier of the dataset to retrieve.
            dataset_version: Version to retrieve: "DRAFT" or a version number. Defaults to DRAFT if absent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets/{datasetId}"),
            path_params=[param[str]("datasetId", dataset_id)],
            query_params=[param[str | None]("datasetVersion", dataset_version)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDatasetResponse],
            error_mapper=get_dataset_error_mapper,
            request_options=request_options,
        )

    def list_datasets(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDatasetsResponse, ListDatasetsErrorBody]:
        """Lists all datasets in the caller's account, paginated.

        Args:
            next_token: The token for the next page of results.
            max_results: The maximum number of datasets to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDatasetsResponse],
            error_mapper=list_datasets_error_mapper,
            request_options=request_options,
        )

    def update_dataset(
        self,
        dataset_id: str,
        *,
        body: DatasetsRequestUpdateDataset | DatasetsRequestUpdateDatasetDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDatasetResponse, UpdateDatasetErrorBody]:
        """Updates a dataset's metadata. Synchronous operation. Only provided fields are updated; omitted fields remain
        unchanged. To modify dataset content, use AddDatasetExamples, UpdateDatasetExamples, or DeleteDatasetExamples.

        Args:
            dataset_id: The unique identifier of the dataset to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets/{datasetId}"),
            path_params=[param[str]("datasetId", dataset_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasetsRequestUpdateDataset | DatasetsRequestUpdateDatasetDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDatasetResponse],
            error_mapper=update_dataset_error_mapper,
            request_options=request_options,
        )


class AsyncDatasetsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_dataset(
        self,
        *,
        body: DatasetsRequest | DatasetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDatasetResponse, CreateDatasetErrorBody]:
        """Creates a new dataset resource asynchronously. Returns immediately with status CREATING. Poll GetDataset
        until status transitions to ACTIVE or CREATE_FAILED.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasetsRequest | DatasetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDatasetResponse],
            error_mapper=create_dataset_error_mapper,
            request_options=request_options,
        )

    async def delete_dataset(
        self,
        dataset_id: str,
        *,
        dataset_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDatasetResponse, DeleteDatasetErrorBody]:
        """Deletes a dataset version or an entire dataset asynchronously. If datasetVersion is absent, deletes all
        versions and the dataset record itself. If provided, deletes only that specific version.

        Args:
            dataset_id: The unique identifier of the dataset to delete.
            dataset_version: Optional version to delete. If absent, deletes the entire dataset. If provided, deletes
                only that specific version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets/{datasetId}"),
            path_params=[param[str]("datasetId", dataset_id)],
            query_params=[param[str | None]("datasetVersion", dataset_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDatasetResponse],
            error_mapper=delete_dataset_error_mapper,
            request_options=request_options,
        )

    async def get_dataset(
        self,
        dataset_id: str,
        *,
        dataset_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDatasetResponse, GetDatasetErrorBody]:
        """Retrieves dataset metadata. Use the datasetVersion query parameter to retrieve a specific version's metadata.
        If absent, defaults to DRAFT. For paginated example content, use ListDatasetExamples.

        Args:
            dataset_id: The unique identifier of the dataset to retrieve.
            dataset_version: Version to retrieve: "DRAFT" or a version number. Defaults to DRAFT if absent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets/{datasetId}"),
            path_params=[param[str]("datasetId", dataset_id)],
            query_params=[param[str | None]("datasetVersion", dataset_version)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDatasetResponse],
            error_mapper=get_dataset_error_mapper,
            request_options=request_options,
        )

    async def list_datasets(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDatasetsResponse, ListDatasetsErrorBody]:
        """Lists all datasets in the caller's account, paginated.

        Args:
            next_token: The token for the next page of results.
            max_results: The maximum number of datasets to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDatasetsResponse],
            error_mapper=list_datasets_error_mapper,
            request_options=request_options,
        )

    async def update_dataset(
        self,
        dataset_id: str,
        *,
        body: DatasetsRequestUpdateDataset | DatasetsRequestUpdateDatasetDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDatasetResponse, UpdateDatasetErrorBody]:
        """Updates a dataset's metadata. Synchronous operation. Only provided fields are updated; omitted fields remain
        unchanged. To modify dataset content, use AddDatasetExamples, UpdateDatasetExamples, or DeleteDatasetExamples.

        Args:
            dataset_id: The unique identifier of the dataset to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/datasets/{datasetId}"),
            path_params=[param[str]("datasetId", dataset_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatasetsRequestUpdateDataset | DatasetsRequestUpdateDatasetDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDatasetResponse],
            error_mapper=update_dataset_error_mapper,
            request_options=request_options,
        )
