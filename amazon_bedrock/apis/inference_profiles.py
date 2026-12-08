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
from ..errors.create_inference_profile_error import (
    CreateInferenceProfileErrorBody,
    create_inference_profile_error_mapper,
)
from ..errors.delete_inference_profile_error import (
    DeleteInferenceProfileErrorBody,
    delete_inference_profile_error_mapper,
)
from ..errors.get_inference_profile_error import GetInferenceProfileErrorBody, get_inference_profile_error_mapper
from ..errors.list_inference_profiles_error import ListInferenceProfilesErrorBody, list_inference_profiles_error_mapper
from ..models.create_inference_profile_response import CreateInferenceProfileResponse
from ..models.enums.type_list_inference_profiles import TypeListInferenceProfilesOrStr
from ..models.get_inference_profile_response import GetInferenceProfileResponse
from ..models.inference_profiles_request import InferenceProfilesRequest, InferenceProfilesRequestDict
from ..models.list_inference_profiles_response import ListInferenceProfilesResponse
from ..server.server import Server


class InferenceProfiles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InferenceProfilesWithRawResponse(client, server, auth)

    def create_inference_profile(
        self,
        *,
        body: InferenceProfilesRequest | InferenceProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateInferenceProfileResponse:
        """Creates an application inference profile to track metrics and costs when invoking a model. To create an
        application inference profile for a foundation model in one region, specify the ARN of the model in that region.
        To create an application inference profile for a foundation model across multiple regions, specify the ARN of
        the system-defined inference profile that contains the regions that you want to route requests to. For more
        information, see Increase throughput and resilience with cross-region inference in Amazon Bedrock. in the Amazon
        Bedrock User Guide.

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
        return unwrap(self._with_raw_response.create_inference_profile(body=body, request_options=request_options))

    def delete_inference_profile(
        self, inference_profile_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an application inference profile. For more information, see Increase throughput and resilience with
        cross-region inference in Amazon Bedrock. in the Amazon Bedrock User Guide.

        Args:
            inference_profile_identifier: The Amazon Resource Name (ARN) or ID of the application inference profile to
                delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_inference_profile(
                inference_profile_identifier, request_options=request_options
            ),
        )

    def get_inference_profile(
        self, inference_profile_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetInferenceProfileResponse:
        """Gets information about an inference profile. For more information, see Increase throughput and resilience
        with cross-region inference in Amazon Bedrock. in the Amazon Bedrock User Guide.

        Args:
            inference_profile_identifier: The ID or Amazon Resource Name (ARN) of the inference profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_inference_profile(inference_profile_identifier, request_options=request_options)
        )

    def list_inference_profiles(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        type_: TypeListInferenceProfilesOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListInferenceProfilesResponse:
        """Returns a list of inference profiles that you can use. For more information, see Increase throughput and
        resilience with cross-region inference in Amazon Bedrock. in the Amazon Bedrock User Guide.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            type_: Filters for inference profiles that match the type you specify. SYSTEM_DEFINED – The inference
                profile is defined by Amazon Bedrock. You can route inference requests across regions with these
                inference profiles. APPLICATION – The inference profile was created by a user. This type of inference
                profile can track metrics and costs when invoking the model in it. The inference profile may route
                requests to one or multiple regions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_inference_profiles(
                max_results=max_results, next_token=next_token, type_=type_, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> InferenceProfilesWithRawResponse:
        return self._with_raw_response


class AsyncInferenceProfiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInferenceProfilesWithRawResponse(client, server, auth)

    async def create_inference_profile(
        self,
        *,
        body: InferenceProfilesRequest | InferenceProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateInferenceProfileResponse:
        """Creates an application inference profile to track metrics and costs when invoking a model. To create an
        application inference profile for a foundation model in one region, specify the ARN of the model in that region.
        To create an application inference profile for a foundation model across multiple regions, specify the ARN of
        the system-defined inference profile that contains the regions that you want to route requests to. For more
        information, see Increase throughput and resilience with cross-region inference in Amazon Bedrock. in the Amazon
        Bedrock User Guide.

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
        return unwrap(
            await self._with_raw_response.create_inference_profile(body=body, request_options=request_options)
        )

    async def delete_inference_profile(
        self, inference_profile_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an application inference profile. For more information, see Increase throughput and resilience with
        cross-region inference in Amazon Bedrock. in the Amazon Bedrock User Guide.

        Args:
            inference_profile_identifier: The Amazon Resource Name (ARN) or ID of the application inference profile to
                delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_inference_profile(
                inference_profile_identifier, request_options=request_options
            ),
        )

    async def get_inference_profile(
        self, inference_profile_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetInferenceProfileResponse:
        """Gets information about an inference profile. For more information, see Increase throughput and resilience
        with cross-region inference in Amazon Bedrock. in the Amazon Bedrock User Guide.

        Args:
            inference_profile_identifier: The ID or Amazon Resource Name (ARN) of the inference profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_inference_profile(
                inference_profile_identifier, request_options=request_options
            ),
        )

    async def list_inference_profiles(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        type_: TypeListInferenceProfilesOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListInferenceProfilesResponse:
        """Returns a list of inference profiles that you can use. For more information, see Increase throughput and
        resilience with cross-region inference in Amazon Bedrock. in the Amazon Bedrock User Guide.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            type_: Filters for inference profiles that match the type you specify. SYSTEM_DEFINED – The inference
                profile is defined by Amazon Bedrock. You can route inference requests across regions with these
                inference profiles. APPLICATION – The inference profile was created by a user. This type of inference
                profile can track metrics and costs when invoking the model in it. The inference profile may route
                requests to one or multiple regions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_inference_profiles(
                max_results=max_results, next_token=next_token, type_=type_, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncInferenceProfilesWithRawResponse:
        return self._with_raw_response


class InferenceProfilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_inference_profile(
        self,
        *,
        body: InferenceProfilesRequest | InferenceProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateInferenceProfileResponse, CreateInferenceProfileErrorBody]:
        """Creates an application inference profile to track metrics and costs when invoking a model. To create an
        application inference profile for a foundation model in one region, specify the ARN of the model in that region.
        To create an application inference profile for a foundation model across multiple regions, specify the ARN of
        the system-defined inference profile that contains the regions that you want to route requests to. For more
        information, see Increase throughput and resilience with cross-region inference in Amazon Bedrock. in the Amazon
        Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/inference-profiles"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InferenceProfilesRequest | InferenceProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateInferenceProfileResponse],
            error_mapper=create_inference_profile_error_mapper,
            request_options=request_options,
        )

    def delete_inference_profile(
        self, inference_profile_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteInferenceProfileErrorBody]:
        """Deletes an application inference profile. For more information, see Increase throughput and resilience with
        cross-region inference in Amazon Bedrock. in the Amazon Bedrock User Guide.

        Args:
            inference_profile_identifier: The Amazon Resource Name (ARN) or ID of the application inference profile to
                delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/inference-profiles/{inferenceProfileIdentifier}"
            ),
            path_params=[param[str]("inferenceProfileIdentifier", inference_profile_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_inference_profile_error_mapper,
            request_options=request_options,
        )

    def get_inference_profile(
        self, inference_profile_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetInferenceProfileResponse, GetInferenceProfileErrorBody]:
        """Gets information about an inference profile. For more information, see Increase throughput and resilience
        with cross-region inference in Amazon Bedrock. in the Amazon Bedrock User Guide.

        Args:
            inference_profile_identifier: The ID or Amazon Resource Name (ARN) of the inference profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/inference-profiles/{inferenceProfileIdentifier}"
            ),
            path_params=[param[str]("inferenceProfileIdentifier", inference_profile_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetInferenceProfileResponse],
            error_mapper=get_inference_profile_error_mapper,
            request_options=request_options,
        )

    def list_inference_profiles(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        type_: TypeListInferenceProfilesOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInferenceProfilesResponse, ListInferenceProfilesErrorBody]:
        """Returns a list of inference profiles that you can use. For more information, see Increase throughput and
        resilience with cross-region inference in Amazon Bedrock. in the Amazon Bedrock User Guide.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            type_: Filters for inference profiles that match the type you specify. SYSTEM_DEFINED – The inference
                profile is defined by Amazon Bedrock. You can route inference requests across regions with these
                inference profiles. APPLICATION – The inference profile was created by a user. This type of inference
                profile can track metrics and costs when invoking the model in it. The inference profile may route
                requests to one or multiple regions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/inference-profiles"
            ),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[TypeListInferenceProfilesOrStr | None]("type", type_),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListInferenceProfilesResponse],
            error_mapper=list_inference_profiles_error_mapper,
            request_options=request_options,
        )


class AsyncInferenceProfilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_inference_profile(
        self,
        *,
        body: InferenceProfilesRequest | InferenceProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateInferenceProfileResponse, CreateInferenceProfileErrorBody]:
        """Creates an application inference profile to track metrics and costs when invoking a model. To create an
        application inference profile for a foundation model in one region, specify the ARN of the model in that region.
        To create an application inference profile for a foundation model across multiple regions, specify the ARN of
        the system-defined inference profile that contains the regions that you want to route requests to. For more
        information, see Increase throughput and resilience with cross-region inference in Amazon Bedrock. in the Amazon
        Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/inference-profiles"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InferenceProfilesRequest | InferenceProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateInferenceProfileResponse],
            error_mapper=create_inference_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_inference_profile(
        self, inference_profile_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteInferenceProfileErrorBody]:
        """Deletes an application inference profile. For more information, see Increase throughput and resilience with
        cross-region inference in Amazon Bedrock. in the Amazon Bedrock User Guide.

        Args:
            inference_profile_identifier: The Amazon Resource Name (ARN) or ID of the application inference profile to
                delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/inference-profiles/{inferenceProfileIdentifier}"
            ),
            path_params=[param[str]("inferenceProfileIdentifier", inference_profile_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_inference_profile_error_mapper,
            request_options=request_options,
        )

    async def get_inference_profile(
        self, inference_profile_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetInferenceProfileResponse, GetInferenceProfileErrorBody]:
        """Gets information about an inference profile. For more information, see Increase throughput and resilience
        with cross-region inference in Amazon Bedrock. in the Amazon Bedrock User Guide.

        Args:
            inference_profile_identifier: The ID or Amazon Resource Name (ARN) of the inference profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/inference-profiles/{inferenceProfileIdentifier}"
            ),
            path_params=[param[str]("inferenceProfileIdentifier", inference_profile_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetInferenceProfileResponse],
            error_mapper=get_inference_profile_error_mapper,
            request_options=request_options,
        )

    async def list_inference_profiles(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        type_: TypeListInferenceProfilesOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInferenceProfilesResponse, ListInferenceProfilesErrorBody]:
        """Returns a list of inference profiles that you can use. For more information, see Increase throughput and
        resilience with cross-region inference in Amazon Bedrock. in the Amazon Bedrock User Guide.

        Args:
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            type_: Filters for inference profiles that match the type you specify. SYSTEM_DEFINED – The inference
                profile is defined by Amazon Bedrock. You can route inference requests across regions with these
                inference profiles. APPLICATION – The inference profile was created by a user. This type of inference
                profile can track metrics and costs when invoking the model in it. The inference profile may route
                requests to one or multiple regions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/inference-profiles"
            ),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[TypeListInferenceProfilesOrStr | None]("type", type_),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListInferenceProfilesResponse],
            error_mapper=list_inference_profiles_error_mapper,
            request_options=request_options,
        )
