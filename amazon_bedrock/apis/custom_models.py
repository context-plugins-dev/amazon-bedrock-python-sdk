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
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_custom_model_error import CreateCustomModelErrorBody, create_custom_model_error_mapper
from ..errors.delete_custom_model_error import DeleteCustomModelErrorBody, delete_custom_model_error_mapper
from ..errors.get_custom_model_error import GetCustomModelErrorBody, get_custom_model_error_mapper
from ..errors.list_custom_models_error import ListCustomModelsErrorBody, list_custom_models_error_mapper
from ..models.create_custom_model_response import CreateCustomModelResponse
from ..models.custom_models_create_custom_model_request import (
    CustomModelsCreateCustomModelRequest,
    CustomModelsCreateCustomModelRequestDict,
)
from ..models.enums.model_status_list_custom_models import ModelStatusListCustomModelsOrStr
from ..models.enums.sort_by import SortByOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.get_custom_model_response import GetCustomModelResponse
from ..models.list_custom_models_response import ListCustomModelsResponse
from ..server.server import Server


class CustomModels:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CustomModelsWithRawResponse(client, server, auth)

    def create_custom_model(
        self,
        *,
        body: CustomModelsCreateCustomModelRequest | CustomModelsCreateCustomModelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCustomModelResponse:
        """Creates a new custom model in Amazon Bedrock. After the model is active, you can use it for inference. You
        can provide the model data source in one of the following ways: customModelDataSource — Specify a SageMaker AI
        model package ARN. Amazon Bedrock resolves the model package to retrieve the model artifacts. This is the
        preferred method for new SageMaker AI training outputs. modelSourceConfig — Specify an Amazon S3 URI pointing to
        the Amazon-managed Amazon S3 bucket containing your model artifacts. To use the model for inference, you must
        purchase Provisioned Throughput for it. You can't use On-demand inference with these custom models. For more
        information about Provisioned Throughput, see Provisioned Throughput. The model appears in ListCustomModels with
        a customizationType of imported. To track the status of the new model, you use the GetCustomModel API operation.
        The model can be in the following states: Creating - Initial state during validation and registration Active -
        Model is ready for use in inference Failed - Creation process encountered an error Related APIs GetCustomModel
        ListCustomModels DeleteCustomModel

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; TooManyTagsException;
                ValidationException InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``ConflictException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_custom_model(body=body, request_options=request_options))

    def delete_custom_model(
        self, model_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a custom model that you created earlier. For more information, see Custom models in the Amazon
        Bedrock User Guide.

        Args:
            model_identifier: Name of the model to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_custom_model(model_identifier, request_options=request_options))

    def get_custom_model(
        self, model_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetCustomModelResponse:
        """Get the properties associated with a Amazon Bedrock custom model that you have created. For more information,
        see Custom models in the Amazon Bedrock User Guide.

        Args:
            model_identifier: Name or Amazon Resource Name (ARN) of the custom model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_custom_model(model_identifier, request_options=request_options))

    def list_custom_models(
        self,
        *,
        creation_time_before: RFC3339DateTime | None = None,
        creation_time_after: RFC3339DateTime | None = None,
        name_contains: str | None = None,
        base_model_arn_equals: str | None = None,
        foundation_model_arn_equals: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        is_owned: bool | None = None,
        model_status: ModelStatusListCustomModelsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCustomModelsResponse:
        """Returns a list of the custom models that you have created with the CreateModelCustomizationJob operation. For
        more information, see Custom models in the Amazon Bedrock User Guide.

        Args:
            creation_time_before: Return custom models created before the specified time.
            creation_time_after: Return custom models created after the specified time.
            name_contains: Return custom models only if the job name contains these characters.
            base_model_arn_equals: Return custom models only if the base model Amazon Resource Name (ARN) matches this
                parameter.
            foundation_model_arn_equals: Return custom models only if the foundation model Amazon Resource Name (ARN)
                matches this parameter.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of models.
            sort_order: The sort order of the results.
            is_owned: Return custom models depending on if the current account owns them (true) or if they were shared
                with the current account (false).
            model_status: The status of them model to filter results by. Possible values include: Creating - Include
                only models that are currently being created and validated. Active - Include only models that have been
                successfully created and are ready for use. Failed - Include only models where the creation process
                failed. If you don't specify a status, the API returns models in all states.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_custom_models(
                creation_time_before=creation_time_before,
                creation_time_after=creation_time_after,
                name_contains=name_contains,
                base_model_arn_equals=base_model_arn_equals,
                foundation_model_arn_equals=foundation_model_arn_equals,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                is_owned=is_owned,
                model_status=model_status,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> CustomModelsWithRawResponse:
        return self._with_raw_response


class AsyncCustomModels:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCustomModelsWithRawResponse(client, server, auth)

    async def create_custom_model(
        self,
        *,
        body: CustomModelsCreateCustomModelRequest | CustomModelsCreateCustomModelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCustomModelResponse:
        """Creates a new custom model in Amazon Bedrock. After the model is active, you can use it for inference. You
        can provide the model data source in one of the following ways: customModelDataSource — Specify a SageMaker AI
        model package ARN. Amazon Bedrock resolves the model package to retrieve the model artifacts. This is the
        preferred method for new SageMaker AI training outputs. modelSourceConfig — Specify an Amazon S3 URI pointing to
        the Amazon-managed Amazon S3 bucket containing your model artifacts. To use the model for inference, you must
        purchase Provisioned Throughput for it. You can't use On-demand inference with these custom models. For more
        information about Provisioned Throughput, see Provisioned Throughput. The model appears in ListCustomModels with
        a customizationType of imported. To track the status of the new model, you use the GetCustomModel API operation.
        The model can be in the following states: Creating - Initial state during validation and registration Active -
        Model is ready for use in inference Failed - Creation process encountered an error Related APIs GetCustomModel
        ListCustomModels DeleteCustomModel

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; TooManyTagsException;
                ValidationException InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``ConflictException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_custom_model(body=body, request_options=request_options))

    async def delete_custom_model(
        self, model_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a custom model that you created earlier. For more information, see Custom models in the Amazon
        Bedrock User Guide.

        Args:
            model_identifier: Name of the model to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_custom_model(model_identifier, request_options=request_options)
        )

    async def get_custom_model(
        self, model_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCustomModelResponse:
        """Get the properties associated with a Amazon Bedrock custom model that you have created. For more information,
        see Custom models in the Amazon Bedrock User Guide.

        Args:
            model_identifier: Name or Amazon Resource Name (ARN) of the custom model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_custom_model(model_identifier, request_options=request_options))

    async def list_custom_models(
        self,
        *,
        creation_time_before: RFC3339DateTime | None = None,
        creation_time_after: RFC3339DateTime | None = None,
        name_contains: str | None = None,
        base_model_arn_equals: str | None = None,
        foundation_model_arn_equals: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        is_owned: bool | None = None,
        model_status: ModelStatusListCustomModelsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCustomModelsResponse:
        """Returns a list of the custom models that you have created with the CreateModelCustomizationJob operation. For
        more information, see Custom models in the Amazon Bedrock User Guide.

        Args:
            creation_time_before: Return custom models created before the specified time.
            creation_time_after: Return custom models created after the specified time.
            name_contains: Return custom models only if the job name contains these characters.
            base_model_arn_equals: Return custom models only if the base model Amazon Resource Name (ARN) matches this
                parameter.
            foundation_model_arn_equals: Return custom models only if the foundation model Amazon Resource Name (ARN)
                matches this parameter.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of models.
            sort_order: The sort order of the results.
            is_owned: Return custom models depending on if the current account owns them (true) or if they were shared
                with the current account (false).
            model_status: The status of them model to filter results by. Possible values include: Creating - Include
                only models that are currently being created and validated. Active - Include only models that have been
                successfully created and are ready for use. Failed - Include only models where the creation process
                failed. If you don't specify a status, the API returns models in all states.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_custom_models(
                creation_time_before=creation_time_before,
                creation_time_after=creation_time_after,
                name_contains=name_contains,
                base_model_arn_equals=base_model_arn_equals,
                foundation_model_arn_equals=foundation_model_arn_equals,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                is_owned=is_owned,
                model_status=model_status,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCustomModelsWithRawResponse:
        return self._with_raw_response


class CustomModelsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_custom_model(
        self,
        *,
        body: CustomModelsCreateCustomModelRequest | CustomModelsCreateCustomModelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCustomModelResponse, CreateCustomModelErrorBody]:
        """Creates a new custom model in Amazon Bedrock. After the model is active, you can use it for inference. You
        can provide the model data source in one of the following ways: customModelDataSource — Specify a SageMaker AI
        model package ARN. Amazon Bedrock resolves the model package to retrieve the model artifacts. This is the
        preferred method for new SageMaker AI training outputs. modelSourceConfig — Specify an Amazon S3 URI pointing to
        the Amazon-managed Amazon S3 bucket containing your model artifacts. To use the model for inference, you must
        purchase Provisioned Throughput for it. You can't use On-demand inference with these custom models. For more
        information about Provisioned Throughput, see Provisioned Throughput. The model appears in ListCustomModels with
        a customizationType of imported. To track the status of the new model, you use the GetCustomModel API operation.
        The model can be in the following states: Creating - Initial state during validation and registration Active -
        Model is ready for use in inference Failed - Creation process encountered an error Related APIs GetCustomModel
        ListCustomModels DeleteCustomModel

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/custom-models/create-custom-model"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomModelsCreateCustomModelRequest | CustomModelsCreateCustomModelRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCustomModelResponse],
            error_mapper=create_custom_model_error_mapper,
            request_options=request_options,
        )

    def delete_custom_model(
        self, model_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCustomModelErrorBody]:
        """Deletes a custom model that you created earlier. For more information, see Custom models in the Amazon
        Bedrock User Guide.

        Args:
            model_identifier: Name of the model to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/custom-models/{modelIdentifier}"
            ),
            path_params=[param[str]("modelIdentifier", model_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_custom_model_error_mapper,
            request_options=request_options,
        )

    def get_custom_model(
        self, model_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCustomModelResponse, GetCustomModelErrorBody]:
        """Get the properties associated with a Amazon Bedrock custom model that you have created. For more information,
        see Custom models in the Amazon Bedrock User Guide.

        Args:
            model_identifier: Name or Amazon Resource Name (ARN) of the custom model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/custom-models/{modelIdentifier}"
            ),
            path_params=[param[str]("modelIdentifier", model_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCustomModelResponse],
            error_mapper=get_custom_model_error_mapper,
            request_options=request_options,
        )

    def list_custom_models(
        self,
        *,
        creation_time_before: RFC3339DateTime | None = None,
        creation_time_after: RFC3339DateTime | None = None,
        name_contains: str | None = None,
        base_model_arn_equals: str | None = None,
        foundation_model_arn_equals: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        is_owned: bool | None = None,
        model_status: ModelStatusListCustomModelsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomModelsResponse, ListCustomModelsErrorBody]:
        """Returns a list of the custom models that you have created with the CreateModelCustomizationJob operation. For
        more information, see Custom models in the Amazon Bedrock User Guide.

        Args:
            creation_time_before: Return custom models created before the specified time.
            creation_time_after: Return custom models created after the specified time.
            name_contains: Return custom models only if the job name contains these characters.
            base_model_arn_equals: Return custom models only if the base model Amazon Resource Name (ARN) matches this
                parameter.
            foundation_model_arn_equals: Return custom models only if the foundation model Amazon Resource Name (ARN)
                matches this parameter.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of models.
            sort_order: The sort order of the results.
            is_owned: Return custom models depending on if the current account owns them (true) or if they were shared
                with the current account (false).
            model_status: The status of them model to filter results by. Possible values include: Creating - Include
                only models that are currently being created and validated. Active - Include only models that have been
                successfully created and are ready for use. Failed - Include only models where the creation process
                failed. If you don't specify a status, the API returns models in all states.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/custom-models"),
            query_params=[
                param[RFC3339DateTime | None]("creationTimeBefore", creation_time_before),
                param[RFC3339DateTime | None]("creationTimeAfter", creation_time_after),
                param[str | None]("nameContains", name_contains),
                param[str | None]("baseModelArnEquals", base_model_arn_equals),
                param[str | None]("foundationModelArnEquals", foundation_model_arn_equals),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[bool | None]("isOwned", is_owned),
                param[ModelStatusListCustomModelsOrStr | None]("modelStatus", model_status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCustomModelsResponse],
            error_mapper=list_custom_models_error_mapper,
            request_options=request_options,
        )


class AsyncCustomModelsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_custom_model(
        self,
        *,
        body: CustomModelsCreateCustomModelRequest | CustomModelsCreateCustomModelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCustomModelResponse, CreateCustomModelErrorBody]:
        """Creates a new custom model in Amazon Bedrock. After the model is active, you can use it for inference. You
        can provide the model data source in one of the following ways: customModelDataSource — Specify a SageMaker AI
        model package ARN. Amazon Bedrock resolves the model package to retrieve the model artifacts. This is the
        preferred method for new SageMaker AI training outputs. modelSourceConfig — Specify an Amazon S3 URI pointing to
        the Amazon-managed Amazon S3 bucket containing your model artifacts. To use the model for inference, you must
        purchase Provisioned Throughput for it. You can't use On-demand inference with these custom models. For more
        information about Provisioned Throughput, see Provisioned Throughput. The model appears in ListCustomModels with
        a customizationType of imported. To track the status of the new model, you use the GetCustomModel API operation.
        The model can be in the following states: Creating - Initial state during validation and registration Active -
        Model is ready for use in inference Failed - Creation process encountered an error Related APIs GetCustomModel
        ListCustomModels DeleteCustomModel

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/custom-models/create-custom-model"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomModelsCreateCustomModelRequest | CustomModelsCreateCustomModelRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCustomModelResponse],
            error_mapper=create_custom_model_error_mapper,
            request_options=request_options,
        )

    async def delete_custom_model(
        self, model_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCustomModelErrorBody]:
        """Deletes a custom model that you created earlier. For more information, see Custom models in the Amazon
        Bedrock User Guide.

        Args:
            model_identifier: Name of the model to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/custom-models/{modelIdentifier}"
            ),
            path_params=[param[str]("modelIdentifier", model_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_custom_model_error_mapper,
            request_options=request_options,
        )

    async def get_custom_model(
        self, model_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCustomModelResponse, GetCustomModelErrorBody]:
        """Get the properties associated with a Amazon Bedrock custom model that you have created. For more information,
        see Custom models in the Amazon Bedrock User Guide.

        Args:
            model_identifier: Name or Amazon Resource Name (ARN) of the custom model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/custom-models/{modelIdentifier}"
            ),
            path_params=[param[str]("modelIdentifier", model_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCustomModelResponse],
            error_mapper=get_custom_model_error_mapper,
            request_options=request_options,
        )

    async def list_custom_models(
        self,
        *,
        creation_time_before: RFC3339DateTime | None = None,
        creation_time_after: RFC3339DateTime | None = None,
        name_contains: str | None = None,
        base_model_arn_equals: str | None = None,
        foundation_model_arn_equals: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        is_owned: bool | None = None,
        model_status: ModelStatusListCustomModelsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomModelsResponse, ListCustomModelsErrorBody]:
        """Returns a list of the custom models that you have created with the CreateModelCustomizationJob operation. For
        more information, see Custom models in the Amazon Bedrock User Guide.

        Args:
            creation_time_before: Return custom models created before the specified time.
            creation_time_after: Return custom models created after the specified time.
            name_contains: Return custom models only if the job name contains these characters.
            base_model_arn_equals: Return custom models only if the base model Amazon Resource Name (ARN) matches this
                parameter.
            foundation_model_arn_equals: Return custom models only if the foundation model Amazon Resource Name (ARN)
                matches this parameter.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            sort_by: The field to sort by in the returned list of models.
            sort_order: The sort order of the results.
            is_owned: Return custom models depending on if the current account owns them (true) or if they were shared
                with the current account (false).
            model_status: The status of them model to filter results by. Possible values include: Creating - Include
                only models that are currently being created and validated. Active - Include only models that have been
                successfully created and are ready for use. Failed - Include only models where the creation process
                failed. If you don't specify a status, the API returns models in all states.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/custom-models"),
            query_params=[
                param[RFC3339DateTime | None]("creationTimeBefore", creation_time_before),
                param[RFC3339DateTime | None]("creationTimeAfter", creation_time_after),
                param[str | None]("nameContains", name_contains),
                param[str | None]("baseModelArnEquals", base_model_arn_equals),
                param[str | None]("foundationModelArnEquals", foundation_model_arn_equals),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
                param[bool | None]("isOwned", is_owned),
                param[ModelStatusListCustomModelsOrStr | None]("modelStatus", model_status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCustomModelsResponse],
            error_mapper=list_custom_models_error_mapper,
            request_options=request_options,
        )
