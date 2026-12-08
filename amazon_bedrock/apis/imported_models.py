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
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_imported_model_error import DeleteImportedModelErrorBody, delete_imported_model_error_mapper
from ..errors.get_imported_model_error import GetImportedModelErrorBody, get_imported_model_error_mapper
from ..errors.list_imported_models_error import ListImportedModelsErrorBody, list_imported_models_error_mapper
from ..models.enums.sort_by import SortByOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.get_imported_model_response import GetImportedModelResponse
from ..models.list_imported_models_response import ListImportedModelsResponse
from ..server.server import Server


class ImportedModels:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ImportedModelsWithRawResponse(client, server, auth)

    def delete_imported_model(
        self, model_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a custom model that you imported earlier. For more information, see Import a customized model in the
        Amazon Bedrock User Guide.

        Args:
            model_identifier: Name of the imported model to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_imported_model(model_identifier, request_options=request_options))

    def get_imported_model(
        self, model_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetImportedModelResponse:
        """Gets properties associated with a customized model you imported.

        Args:
            model_identifier: Name or Amazon Resource Name (ARN) of the imported model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_imported_model(model_identifier, request_options=request_options))

    def list_imported_models(
        self,
        *,
        creation_time_before: RFC3339DateTime | None = None,
        creation_time_after: RFC3339DateTime | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListImportedModelsResponse:
        """Returns a list of models you've imported. You can filter the results to return based on one or more criteria.
        For more information, see Import a customized model in the Amazon Bedrock User Guide.

        Args:
            creation_time_before: Return imported models that created before the specified time.
            creation_time_after: Return imported models that were created after the specified time.
            name_contains: Return imported models only if the model name contains these characters.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of imported models.
            sort_order: Specifies whetehr to sort the results in ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_imported_models(
                creation_time_before=creation_time_before,
                creation_time_after=creation_time_after,
                name_contains=name_contains,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ImportedModelsWithRawResponse:
        return self._with_raw_response


class AsyncImportedModels:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncImportedModelsWithRawResponse(client, server, auth)

    async def delete_imported_model(
        self, model_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a custom model that you imported earlier. For more information, see Import a customized model in the
        Amazon Bedrock User Guide.

        Args:
            model_identifier: Name of the imported model to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_imported_model(model_identifier, request_options=request_options)
        )

    async def get_imported_model(
        self, model_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetImportedModelResponse:
        """Gets properties associated with a customized model you imported.

        Args:
            model_identifier: Name or Amazon Resource Name (ARN) of the imported model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_imported_model(model_identifier, request_options=request_options)
        )

    async def list_imported_models(
        self,
        *,
        creation_time_before: RFC3339DateTime | None = None,
        creation_time_after: RFC3339DateTime | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListImportedModelsResponse:
        """Returns a list of models you've imported. You can filter the results to return based on one or more criteria.
        For more information, see Import a customized model in the Amazon Bedrock User Guide.

        Args:
            creation_time_before: Return imported models that created before the specified time.
            creation_time_after: Return imported models that were created after the specified time.
            name_contains: Return imported models only if the model name contains these characters.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of imported models.
            sort_order: Specifies whetehr to sort the results in ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_imported_models(
                creation_time_before=creation_time_before,
                creation_time_after=creation_time_after,
                name_contains=name_contains,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncImportedModelsWithRawResponse:
        return self._with_raw_response


class ImportedModelsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_imported_model(
        self, model_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteImportedModelErrorBody]:
        """Deletes a custom model that you imported earlier. For more information, see Import a customized model in the
        Amazon Bedrock User Guide.

        Args:
            model_identifier: Name of the imported model to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/imported-models/{modelIdentifier}"
            ),
            path_params=[param[str]("modelIdentifier", model_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_imported_model_error_mapper,
            request_options=request_options,
        )

    def get_imported_model(
        self, model_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetImportedModelResponse, GetImportedModelErrorBody]:
        """Gets properties associated with a customized model you imported.

        Args:
            model_identifier: Name or Amazon Resource Name (ARN) of the imported model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/imported-models/{modelIdentifier}"
            ),
            path_params=[param[str]("modelIdentifier", model_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetImportedModelResponse],
            error_mapper=get_imported_model_error_mapper,
            request_options=request_options,
        )

    def list_imported_models(
        self,
        *,
        creation_time_before: RFC3339DateTime | None = None,
        creation_time_after: RFC3339DateTime | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImportedModelsResponse, ListImportedModelsErrorBody]:
        """Returns a list of models you've imported. You can filter the results to return based on one or more criteria.
        For more information, see Import a customized model in the Amazon Bedrock User Guide.

        Args:
            creation_time_before: Return imported models that created before the specified time.
            creation_time_after: Return imported models that were created after the specified time.
            name_contains: Return imported models only if the model name contains these characters.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of imported models.
            sort_order: Specifies whetehr to sort the results in ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/imported-models"),
            query_params=[
                param[RFC3339DateTime | None]("creationTimeBefore", creation_time_before),
                param[RFC3339DateTime | None]("creationTimeAfter", creation_time_after),
                param[str | None]("nameContains", name_contains),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListImportedModelsResponse],
            error_mapper=list_imported_models_error_mapper,
            request_options=request_options,
        )


class AsyncImportedModelsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_imported_model(
        self, model_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteImportedModelErrorBody]:
        """Deletes a custom model that you imported earlier. For more information, see Import a customized model in the
        Amazon Bedrock User Guide.

        Args:
            model_identifier: Name of the imported model to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/imported-models/{modelIdentifier}"
            ),
            path_params=[param[str]("modelIdentifier", model_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_imported_model_error_mapper,
            request_options=request_options,
        )

    async def get_imported_model(
        self, model_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetImportedModelResponse, GetImportedModelErrorBody]:
        """Gets properties associated with a customized model you imported.

        Args:
            model_identifier: Name or Amazon Resource Name (ARN) of the imported model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/imported-models/{modelIdentifier}"
            ),
            path_params=[param[str]("modelIdentifier", model_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetImportedModelResponse],
            error_mapper=get_imported_model_error_mapper,
            request_options=request_options,
        )

    async def list_imported_models(
        self,
        *,
        creation_time_before: RFC3339DateTime | None = None,
        creation_time_after: RFC3339DateTime | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImportedModelsResponse, ListImportedModelsErrorBody]:
        """Returns a list of models you've imported. You can filter the results to return based on one or more criteria.
        For more information, see Import a customized model in the Amazon Bedrock User Guide.

        Args:
            creation_time_before: Return imported models that created before the specified time.
            creation_time_after: Return imported models that were created after the specified time.
            name_contains: Return imported models only if the model name contains these characters.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of imported models.
            sort_order: Specifies whetehr to sort the results in ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/imported-models"),
            query_params=[
                param[RFC3339DateTime | None]("creationTimeBefore", creation_time_before),
                param[RFC3339DateTime | None]("creationTimeAfter", creation_time_after),
                param[str | None]("nameContains", name_contains),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListImportedModelsResponse],
            error_mapper=list_imported_models_error_mapper,
            request_options=request_options,
        )
