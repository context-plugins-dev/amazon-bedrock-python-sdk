from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_foundation_model_error import GetFoundationModelErrorBody, get_foundation_model_error_mapper
from ..errors.list_foundation_models_error import ListFoundationModelsErrorBody, list_foundation_models_error_mapper
from ..models.enums.by_customization_type import ByCustomizationTypeOrStr
from ..models.enums.by_inference_type import ByInferenceTypeOrStr
from ..models.enums.by_output_modality import ByOutputModalityOrStr
from ..models.get_foundation_model_response import GetFoundationModelResponse
from ..models.list_foundation_models_response import ListFoundationModelsResponse
from ..server.server import Server


class FoundationModels:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FoundationModelsWithRawResponse(client, server, auth)

    def get_foundation_model(
        self, model_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetFoundationModelResponse:
        """Get details about a Amazon Bedrock foundation model.

        Args:
            model_identifier: The model identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_foundation_model(model_identifier, request_options=request_options))

    def list_foundation_models(
        self,
        *,
        by_provider: str | None = None,
        by_customization_type: ByCustomizationTypeOrStr | None = None,
        by_output_modality: ByOutputModalityOrStr | None = None,
        by_inference_type: ByInferenceTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFoundationModelsResponse:
        """Lists Amazon Bedrock foundation models that you can use. You can filter the results with the request
        parameters. For more information, see Foundation models in the Amazon Bedrock User Guide.

        Args:
            by_provider: Return models belonging to the model provider that you specify.
            by_customization_type: Return models that support the customization type that you specify. For more
                information, see Custom models in the Amazon Bedrock User Guide.
            by_output_modality: Return models that support the output modality that you specify.
            by_inference_type: Return models that support the inference type that you specify. For more information, see
                Provisioned Throughput in the Amazon Bedrock User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_foundation_models(
                by_provider=by_provider,
                by_customization_type=by_customization_type,
                by_output_modality=by_output_modality,
                by_inference_type=by_inference_type,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> FoundationModelsWithRawResponse:
        return self._with_raw_response


class AsyncFoundationModels:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFoundationModelsWithRawResponse(client, server, auth)

    async def get_foundation_model(
        self, model_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetFoundationModelResponse:
        """Get details about a Amazon Bedrock foundation model.

        Args:
            model_identifier: The model identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_foundation_model(model_identifier, request_options=request_options)
        )

    async def list_foundation_models(
        self,
        *,
        by_provider: str | None = None,
        by_customization_type: ByCustomizationTypeOrStr | None = None,
        by_output_modality: ByOutputModalityOrStr | None = None,
        by_inference_type: ByInferenceTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFoundationModelsResponse:
        """Lists Amazon Bedrock foundation models that you can use. You can filter the results with the request
        parameters. For more information, see Foundation models in the Amazon Bedrock User Guide.

        Args:
            by_provider: Return models belonging to the model provider that you specify.
            by_customization_type: Return models that support the customization type that you specify. For more
                information, see Custom models in the Amazon Bedrock User Guide.
            by_output_modality: Return models that support the output modality that you specify.
            by_inference_type: Return models that support the inference type that you specify. For more information, see
                Provisioned Throughput in the Amazon Bedrock User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_foundation_models(
                by_provider=by_provider,
                by_customization_type=by_customization_type,
                by_output_modality=by_output_modality,
                by_inference_type=by_inference_type,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncFoundationModelsWithRawResponse:
        return self._with_raw_response


class FoundationModelsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_foundation_model(
        self, model_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetFoundationModelResponse, GetFoundationModelErrorBody]:
        """Get details about a Amazon Bedrock foundation model.

        Args:
            model_identifier: The model identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/foundation-models/{modelIdentifier}"
            ),
            path_params=[param[str]("modelIdentifier", model_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFoundationModelResponse],
            error_mapper=get_foundation_model_error_mapper,
            request_options=request_options,
        )

    def list_foundation_models(
        self,
        *,
        by_provider: str | None = None,
        by_customization_type: ByCustomizationTypeOrStr | None = None,
        by_output_modality: ByOutputModalityOrStr | None = None,
        by_inference_type: ByInferenceTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFoundationModelsResponse, ListFoundationModelsErrorBody]:
        """Lists Amazon Bedrock foundation models that you can use. You can filter the results with the request
        parameters. For more information, see Foundation models in the Amazon Bedrock User Guide.

        Args:
            by_provider: Return models belonging to the model provider that you specify.
            by_customization_type: Return models that support the customization type that you specify. For more
                information, see Custom models in the Amazon Bedrock User Guide.
            by_output_modality: Return models that support the output modality that you specify.
            by_inference_type: Return models that support the inference type that you specify. For more information, see
                Provisioned Throughput in the Amazon Bedrock User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/foundation-models"
            ),
            query_params=[
                param[str | None]("byProvider", by_provider),
                param[ByCustomizationTypeOrStr | None]("byCustomizationType", by_customization_type),
                param[ByOutputModalityOrStr | None]("byOutputModality", by_output_modality),
                param[ByInferenceTypeOrStr | None]("byInferenceType", by_inference_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFoundationModelsResponse],
            error_mapper=list_foundation_models_error_mapper,
            request_options=request_options,
        )


class AsyncFoundationModelsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_foundation_model(
        self, model_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetFoundationModelResponse, GetFoundationModelErrorBody]:
        """Get details about a Amazon Bedrock foundation model.

        Args:
            model_identifier: The model identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/foundation-models/{modelIdentifier}"
            ),
            path_params=[param[str]("modelIdentifier", model_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFoundationModelResponse],
            error_mapper=get_foundation_model_error_mapper,
            request_options=request_options,
        )

    async def list_foundation_models(
        self,
        *,
        by_provider: str | None = None,
        by_customization_type: ByCustomizationTypeOrStr | None = None,
        by_output_modality: ByOutputModalityOrStr | None = None,
        by_inference_type: ByInferenceTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFoundationModelsResponse, ListFoundationModelsErrorBody]:
        """Lists Amazon Bedrock foundation models that you can use. You can filter the results with the request
        parameters. For more information, see Foundation models in the Amazon Bedrock User Guide.

        Args:
            by_provider: Return models belonging to the model provider that you specify.
            by_customization_type: Return models that support the customization type that you specify. For more
                information, see Custom models in the Amazon Bedrock User Guide.
            by_output_modality: Return models that support the output modality that you specify.
            by_inference_type: Return models that support the inference type that you specify. For more information, see
                Provisioned Throughput in the Amazon Bedrock User Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/foundation-models"
            ),
            query_params=[
                param[str | None]("byProvider", by_provider),
                param[ByCustomizationTypeOrStr | None]("byCustomizationType", by_customization_type),
                param[ByOutputModalityOrStr | None]("byOutputModality", by_output_modality),
                param[ByInferenceTypeOrStr | None]("byInferenceType", by_inference_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFoundationModelsResponse],
            error_mapper=list_foundation_models_error_mapper,
            request_options=request_options,
        )
