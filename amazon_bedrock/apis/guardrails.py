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
from ..errors.create_guardrail_error import CreateGuardrailErrorBody, create_guardrail_error_mapper
from ..errors.create_guardrail_version_error import (
    CreateGuardrailVersionErrorBody,
    create_guardrail_version_error_mapper,
)
from ..errors.delete_guardrail_error import DeleteGuardrailErrorBody, delete_guardrail_error_mapper
from ..errors.get_guardrail_error import GetGuardrailErrorBody, get_guardrail_error_mapper
from ..errors.list_guardrails_error import ListGuardrailsErrorBody, list_guardrails_error_mapper
from ..errors.update_guardrail_error import UpdateGuardrailErrorBody, update_guardrail_error_mapper
from ..models.create_guardrail_response import CreateGuardrailResponse
from ..models.create_guardrail_version_response import CreateGuardrailVersionResponse
from ..models.get_guardrail_response import GetGuardrailResponse
from ..models.guardrails_request import GuardrailsRequest, GuardrailsRequestDict
from ..models.guardrails_request_create_guardrail import (
    GuardrailsRequestCreateGuardrail,
    GuardrailsRequestCreateGuardrailDict,
)
from ..models.guardrails_request_update_guardrail import (
    GuardrailsRequestUpdateGuardrail,
    GuardrailsRequestUpdateGuardrailDict,
)
from ..models.list_guardrails_response import ListGuardrailsResponse
from ..models.update_guardrail_response import UpdateGuardrailResponse
from ..server.server import Server


class Guardrails:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GuardrailsWithRawResponse(client, server, auth)

    def create_guardrail(
        self,
        *,
        body: GuardrailsRequestCreateGuardrail | GuardrailsRequestCreateGuardrailDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGuardrailResponse:
        """Creates a guardrail to block topics and to implement safeguards for your generative AI applications. You can
        configure the following policies in a guardrail to avoid undesirable and harmful content, filter out denied
        topics and words, and remove sensitive information for privacy protection. Content filters - Adjust filter
        strengths to block input prompts or model responses containing harmful content. Denied topics - Define a set of
        topics that are undesirable in the context of your application. These topics will be blocked if detected in user
        queries or model responses. Word filters - Configure filters to block undesirable words, phrases, and profanity.
        Such words can include offensive terms, competitor names etc. Sensitive information filters - Block or mask
        sensitive information such as personally identifiable information (PII) or custom regex in user inputs and model
        responses. In addition to the above policies, you can also configure the messages to be returned to the user if
        a user input or model response is in violation of the policies defined in the guardrail. For more information,
        see Amazon Bedrock Guardrails in the Amazon Bedrock User Guide.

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
        return unwrap(self._with_raw_response.create_guardrail(body=body, request_options=request_options))

    def create_guardrail_version(
        self,
        guardrail_identifier: str,
        *,
        body: GuardrailsRequest | GuardrailsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGuardrailVersionResponse:
        """Creates a version of the guardrail. Use this API to create a snapshot of the guardrail when you are satisfied
        with a configuration, or to compare the configuration with another version.

        Args:
            guardrail_identifier: The unique identifier of the guardrail. This can be an ID or the ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_guardrail_version(
                guardrail_identifier, body=body, request_options=request_options
            ),
        )

    def delete_guardrail(
        self,
        guardrail_identifier: str,
        *,
        guardrail_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a guardrail. To delete a guardrail, only specify the ARN of the guardrail in the guardrailIdentifier
        field. If you delete a guardrail, all of its versions will be deleted. To delete a version of a guardrail,
        specify the ARN of the guardrail in the guardrailIdentifier field and the version in the guardrailVersion field.

        Args:
            guardrail_identifier: The unique identifier of the guardrail. This can be an ID or the ARN.
            guardrail_version: The version of the guardrail.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ResourceInUseException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_guardrail(
                guardrail_identifier, guardrail_version=guardrail_version, request_options=request_options
            ),
        )

    def get_guardrail(
        self,
        guardrail_identifier: str,
        *,
        guardrail_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetGuardrailResponse:
        """Gets details about a guardrail. If you don't specify a version, the response returns details for the DRAFT
        version.

        Args:
            guardrail_identifier: The unique identifier of the guardrail for which to get details. This can be an ID or
                the ARN.
            guardrail_version: The version of the guardrail for which to get details. If you don't specify a version,
                the response returns details for the DRAFT version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_guardrail(
                guardrail_identifier, guardrail_version=guardrail_version, request_options=request_options
            ),
        )

    def list_guardrails(
        self,
        *,
        guardrail_identifier: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGuardrailsResponse:
        """Lists details about all the guardrails in an account. To list the DRAFT version of all your guardrails, don't
        specify the guardrailIdentifier field. To list all versions of a guardrail, specify the ARN of the guardrail in
        the guardrailIdentifier field. You can set the maximum number of results to return in a response in the
        maxResults field. If there are more results than the number you set, the response returns a nextToken that you
        can send in another ListGuardrails request to see the next batch of results.

        Args:
            guardrail_identifier: The unique identifier of the guardrail. This can be an ID or the ARN.
            max_results: The maximum number of results to return in the response.
            next_token: If there are more results than were returned in the response, the response returns a nextToken
                that you can send in another ListGuardrails request to see the next batch of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_guardrails(
                guardrail_identifier=guardrail_identifier,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_guardrail(
        self,
        guardrail_identifier: str,
        *,
        body: GuardrailsRequestUpdateGuardrail | GuardrailsRequestUpdateGuardrailDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateGuardrailResponse:
        """Updates a guardrail with the values you specify. Specify a name and optional description. Specify messages
        for when the guardrail successfully blocks a prompt or a model response in the blockedInputMessaging and
        blockedOutputsMessaging fields. Specify topics for the guardrail to deny in the topicPolicyConfig object. Each
        GuardrailTopicConfig object in the topicsConfig list pertains to one topic. Give a name and description so that
        the guardrail can properly identify the topic. Specify DENY in the type field. (Optional) Provide up to five
        prompts that you would categorize as belonging to the topic in the examples list. Specify filter strengths for
        the harmful categories defined in Amazon Bedrock in the contentPolicyConfig object. Each
        GuardrailContentFilterConfig object in the filtersConfig list pertains to a harmful category. For more
        information, see Content filters. For more information about the fields in a content filter, see
        GuardrailContentFilterConfig. Specify the category in the type field. Specify the strength of the filter for
        prompts in the inputStrength field and for model responses in the strength field of the
        GuardrailContentFilterConfig. (Optional) For security, incl

        Args:
            guardrail_identifier: The unique identifier of the guardrail. This can be an ID or the ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_guardrail(guardrail_identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> GuardrailsWithRawResponse:
        return self._with_raw_response


class AsyncGuardrails:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGuardrailsWithRawResponse(client, server, auth)

    async def create_guardrail(
        self,
        *,
        body: GuardrailsRequestCreateGuardrail | GuardrailsRequestCreateGuardrailDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGuardrailResponse:
        """Creates a guardrail to block topics and to implement safeguards for your generative AI applications. You can
        configure the following policies in a guardrail to avoid undesirable and harmful content, filter out denied
        topics and words, and remove sensitive information for privacy protection. Content filters - Adjust filter
        strengths to block input prompts or model responses containing harmful content. Denied topics - Define a set of
        topics that are undesirable in the context of your application. These topics will be blocked if detected in user
        queries or model responses. Word filters - Configure filters to block undesirable words, phrases, and profanity.
        Such words can include offensive terms, competitor names etc. Sensitive information filters - Block or mask
        sensitive information such as personally identifiable information (PII) or custom regex in user inputs and model
        responses. In addition to the above policies, you can also configure the messages to be returned to the user if
        a user input or model response is in violation of the policies defined in the guardrail. For more information,
        see Amazon Bedrock Guardrails in the Amazon Bedrock User Guide.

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
        return unwrap(await self._with_raw_response.create_guardrail(body=body, request_options=request_options))

    async def create_guardrail_version(
        self,
        guardrail_identifier: str,
        *,
        body: GuardrailsRequest | GuardrailsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGuardrailVersionResponse:
        """Creates a version of the guardrail. Use this API to create a snapshot of the guardrail when you are satisfied
        with a configuration, or to compare the configuration with another version.

        Args:
            guardrail_identifier: The unique identifier of the guardrail. This can be an ID or the ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_guardrail_version(
                guardrail_identifier, body=body, request_options=request_options
            ),
        )

    async def delete_guardrail(
        self,
        guardrail_identifier: str,
        *,
        guardrail_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a guardrail. To delete a guardrail, only specify the ARN of the guardrail in the guardrailIdentifier
        field. If you delete a guardrail, all of its versions will be deleted. To delete a version of a guardrail,
        specify the ARN of the guardrail in the guardrailIdentifier field and the version in the guardrailVersion field.

        Args:
            guardrail_identifier: The unique identifier of the guardrail. This can be an ID or the ARN.
            guardrail_version: The version of the guardrail.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ResourceInUseException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_guardrail(
                guardrail_identifier, guardrail_version=guardrail_version, request_options=request_options
            ),
        )

    async def get_guardrail(
        self,
        guardrail_identifier: str,
        *,
        guardrail_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetGuardrailResponse:
        """Gets details about a guardrail. If you don't specify a version, the response returns details for the DRAFT
        version.

        Args:
            guardrail_identifier: The unique identifier of the guardrail for which to get details. This can be an ID or
                the ARN.
            guardrail_version: The version of the guardrail for which to get details. If you don't specify a version,
                the response returns details for the DRAFT version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_guardrail(
                guardrail_identifier, guardrail_version=guardrail_version, request_options=request_options
            ),
        )

    async def list_guardrails(
        self,
        *,
        guardrail_identifier: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGuardrailsResponse:
        """Lists details about all the guardrails in an account. To list the DRAFT version of all your guardrails, don't
        specify the guardrailIdentifier field. To list all versions of a guardrail, specify the ARN of the guardrail in
        the guardrailIdentifier field. You can set the maximum number of results to return in a response in the
        maxResults field. If there are more results than the number you set, the response returns a nextToken that you
        can send in another ListGuardrails request to see the next batch of results.

        Args:
            guardrail_identifier: The unique identifier of the guardrail. This can be an ID or the ARN.
            max_results: The maximum number of results to return in the response.
            next_token: If there are more results than were returned in the response, the response returns a nextToken
                that you can send in another ListGuardrails request to see the next batch of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_guardrails(
                guardrail_identifier=guardrail_identifier,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_guardrail(
        self,
        guardrail_identifier: str,
        *,
        body: GuardrailsRequestUpdateGuardrail | GuardrailsRequestUpdateGuardrailDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateGuardrailResponse:
        """Updates a guardrail with the values you specify. Specify a name and optional description. Specify messages
        for when the guardrail successfully blocks a prompt or a model response in the blockedInputMessaging and
        blockedOutputsMessaging fields. Specify topics for the guardrail to deny in the topicPolicyConfig object. Each
        GuardrailTopicConfig object in the topicsConfig list pertains to one topic. Give a name and description so that
        the guardrail can properly identify the topic. Specify DENY in the type field. (Optional) Provide up to five
        prompts that you would categorize as belonging to the topic in the examples list. Specify filter strengths for
        the harmful categories defined in Amazon Bedrock in the contentPolicyConfig object. Each
        GuardrailContentFilterConfig object in the filtersConfig list pertains to a harmful category. For more
        information, see Content filters. For more information about the fields in a content filter, see
        GuardrailContentFilterConfig. Specify the category in the type field. Specify the strength of the filter for
        prompts in the inputStrength field and for model responses in the strength field of the
        GuardrailContentFilterConfig. (Optional) For security, incl

        Args:
            guardrail_identifier: The unique identifier of the guardrail. This can be an ID or the ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_guardrail(
                guardrail_identifier, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGuardrailsWithRawResponse:
        return self._with_raw_response


class GuardrailsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_guardrail(
        self,
        *,
        body: GuardrailsRequestCreateGuardrail | GuardrailsRequestCreateGuardrailDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGuardrailResponse, CreateGuardrailErrorBody]:
        """Creates a guardrail to block topics and to implement safeguards for your generative AI applications. You can
        configure the following policies in a guardrail to avoid undesirable and harmful content, filter out denied
        topics and words, and remove sensitive information for privacy protection. Content filters - Adjust filter
        strengths to block input prompts or model responses containing harmful content. Denied topics - Define a set of
        topics that are undesirable in the context of your application. These topics will be blocked if detected in user
        queries or model responses. Word filters - Configure filters to block undesirable words, phrases, and profanity.
        Such words can include offensive terms, competitor names etc. Sensitive information filters - Block or mask
        sensitive information such as personally identifiable information (PII) or custom regex in user inputs and model
        responses. In addition to the above policies, you can also configure the messages to be returned to the user if
        a user input or model response is in violation of the policies defined in the guardrail. For more information,
        see Amazon Bedrock Guardrails in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/guardrails"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GuardrailsRequestCreateGuardrail | GuardrailsRequestCreateGuardrailDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGuardrailResponse],
            error_mapper=create_guardrail_error_mapper,
            request_options=request_options,
        )

    def create_guardrail_version(
        self,
        guardrail_identifier: str,
        *,
        body: GuardrailsRequest | GuardrailsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGuardrailVersionResponse, CreateGuardrailVersionErrorBody]:
        """Creates a version of the guardrail. Use this API to create a snapshot of the guardrail when you are satisfied
        with a configuration, or to compare the configuration with another version.

        Args:
            guardrail_identifier: The unique identifier of the guardrail. This can be an ID or the ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/guardrails/{guardrailIdentifier}"
            ),
            path_params=[param[str]("guardrailIdentifier", guardrail_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GuardrailsRequest | GuardrailsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGuardrailVersionResponse],
            error_mapper=create_guardrail_version_error_mapper,
            request_options=request_options,
        )

    def delete_guardrail(
        self,
        guardrail_identifier: str,
        *,
        guardrail_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteGuardrailErrorBody]:
        """Deletes a guardrail. To delete a guardrail, only specify the ARN of the guardrail in the guardrailIdentifier
        field. If you delete a guardrail, all of its versions will be deleted. To delete a version of a guardrail,
        specify the ARN of the guardrail in the guardrailIdentifier field and the version in the guardrailVersion field.

        Args:
            guardrail_identifier: The unique identifier of the guardrail. This can be an ID or the ARN.
            guardrail_version: The version of the guardrail.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/guardrails/{guardrailIdentifier}"
            ),
            path_params=[param[str]("guardrailIdentifier", guardrail_identifier)],
            query_params=[param[str | None]("guardrailVersion", guardrail_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_guardrail_error_mapper,
            request_options=request_options,
        )

    def get_guardrail(
        self,
        guardrail_identifier: str,
        *,
        guardrail_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetGuardrailResponse, GetGuardrailErrorBody]:
        """Gets details about a guardrail. If you don't specify a version, the response returns details for the DRAFT
        version.

        Args:
            guardrail_identifier: The unique identifier of the guardrail for which to get details. This can be an ID or
                the ARN.
            guardrail_version: The version of the guardrail for which to get details. If you don't specify a version,
                the response returns details for the DRAFT version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/guardrails/{guardrailIdentifier}"
            ),
            path_params=[param[str]("guardrailIdentifier", guardrail_identifier)],
            query_params=[param[str | None]("guardrailVersion", guardrail_version)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetGuardrailResponse],
            error_mapper=get_guardrail_error_mapper,
            request_options=request_options,
        )

    def list_guardrails(
        self,
        *,
        guardrail_identifier: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGuardrailsResponse, ListGuardrailsErrorBody]:
        """Lists details about all the guardrails in an account. To list the DRAFT version of all your guardrails, don't
        specify the guardrailIdentifier field. To list all versions of a guardrail, specify the ARN of the guardrail in
        the guardrailIdentifier field. You can set the maximum number of results to return in a response in the
        maxResults field. If there are more results than the number you set, the response returns a nextToken that you
        can send in another ListGuardrails request to see the next batch of results.

        Args:
            guardrail_identifier: The unique identifier of the guardrail. This can be an ID or the ARN.
            max_results: The maximum number of results to return in the response.
            next_token: If there are more results than were returned in the response, the response returns a nextToken
                that you can send in another ListGuardrails request to see the next batch of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/guardrails"),
            query_params=[
                param[str | None]("guardrailIdentifier", guardrail_identifier),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGuardrailsResponse],
            error_mapper=list_guardrails_error_mapper,
            request_options=request_options,
        )

    def update_guardrail(
        self,
        guardrail_identifier: str,
        *,
        body: GuardrailsRequestUpdateGuardrail | GuardrailsRequestUpdateGuardrailDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGuardrailResponse, UpdateGuardrailErrorBody]:
        """Updates a guardrail with the values you specify. Specify a name and optional description. Specify messages
        for when the guardrail successfully blocks a prompt or a model response in the blockedInputMessaging and
        blockedOutputsMessaging fields. Specify topics for the guardrail to deny in the topicPolicyConfig object. Each
        GuardrailTopicConfig object in the topicsConfig list pertains to one topic. Give a name and description so that
        the guardrail can properly identify the topic. Specify DENY in the type field. (Optional) Provide up to five
        prompts that you would categorize as belonging to the topic in the examples list. Specify filter strengths for
        the harmful categories defined in Amazon Bedrock in the contentPolicyConfig object. Each
        GuardrailContentFilterConfig object in the filtersConfig list pertains to a harmful category. For more
        information, see Content filters. For more information about the fields in a content filter, see
        GuardrailContentFilterConfig. Specify the category in the type field. Specify the strength of the filter for
        prompts in the inputStrength field and for model responses in the strength field of the
        GuardrailContentFilterConfig. (Optional) For security, incl

        Args:
            guardrail_identifier: The unique identifier of the guardrail. This can be an ID or the ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/guardrails/{guardrailIdentifier}"
            ),
            path_params=[param[str]("guardrailIdentifier", guardrail_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GuardrailsRequestUpdateGuardrail | GuardrailsRequestUpdateGuardrailDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateGuardrailResponse],
            error_mapper=update_guardrail_error_mapper,
            request_options=request_options,
        )


class AsyncGuardrailsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_guardrail(
        self,
        *,
        body: GuardrailsRequestCreateGuardrail | GuardrailsRequestCreateGuardrailDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGuardrailResponse, CreateGuardrailErrorBody]:
        """Creates a guardrail to block topics and to implement safeguards for your generative AI applications. You can
        configure the following policies in a guardrail to avoid undesirable and harmful content, filter out denied
        topics and words, and remove sensitive information for privacy protection. Content filters - Adjust filter
        strengths to block input prompts or model responses containing harmful content. Denied topics - Define a set of
        topics that are undesirable in the context of your application. These topics will be blocked if detected in user
        queries or model responses. Word filters - Configure filters to block undesirable words, phrases, and profanity.
        Such words can include offensive terms, competitor names etc. Sensitive information filters - Block or mask
        sensitive information such as personally identifiable information (PII) or custom regex in user inputs and model
        responses. In addition to the above policies, you can also configure the messages to be returned to the user if
        a user input or model response is in violation of the policies defined in the guardrail. For more information,
        see Amazon Bedrock Guardrails in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/guardrails"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GuardrailsRequestCreateGuardrail | GuardrailsRequestCreateGuardrailDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGuardrailResponse],
            error_mapper=create_guardrail_error_mapper,
            request_options=request_options,
        )

    async def create_guardrail_version(
        self,
        guardrail_identifier: str,
        *,
        body: GuardrailsRequest | GuardrailsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGuardrailVersionResponse, CreateGuardrailVersionErrorBody]:
        """Creates a version of the guardrail. Use this API to create a snapshot of the guardrail when you are satisfied
        with a configuration, or to compare the configuration with another version.

        Args:
            guardrail_identifier: The unique identifier of the guardrail. This can be an ID or the ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/guardrails/{guardrailIdentifier}"
            ),
            path_params=[param[str]("guardrailIdentifier", guardrail_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GuardrailsRequest | GuardrailsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGuardrailVersionResponse],
            error_mapper=create_guardrail_version_error_mapper,
            request_options=request_options,
        )

    async def delete_guardrail(
        self,
        guardrail_identifier: str,
        *,
        guardrail_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteGuardrailErrorBody]:
        """Deletes a guardrail. To delete a guardrail, only specify the ARN of the guardrail in the guardrailIdentifier
        field. If you delete a guardrail, all of its versions will be deleted. To delete a version of a guardrail,
        specify the ARN of the guardrail in the guardrailIdentifier field and the version in the guardrailVersion field.

        Args:
            guardrail_identifier: The unique identifier of the guardrail. This can be an ID or the ARN.
            guardrail_version: The version of the guardrail.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/guardrails/{guardrailIdentifier}"
            ),
            path_params=[param[str]("guardrailIdentifier", guardrail_identifier)],
            query_params=[param[str | None]("guardrailVersion", guardrail_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_guardrail_error_mapper,
            request_options=request_options,
        )

    async def get_guardrail(
        self,
        guardrail_identifier: str,
        *,
        guardrail_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetGuardrailResponse, GetGuardrailErrorBody]:
        """Gets details about a guardrail. If you don't specify a version, the response returns details for the DRAFT
        version.

        Args:
            guardrail_identifier: The unique identifier of the guardrail for which to get details. This can be an ID or
                the ARN.
            guardrail_version: The version of the guardrail for which to get details. If you don't specify a version,
                the response returns details for the DRAFT version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/guardrails/{guardrailIdentifier}"
            ),
            path_params=[param[str]("guardrailIdentifier", guardrail_identifier)],
            query_params=[param[str | None]("guardrailVersion", guardrail_version)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetGuardrailResponse],
            error_mapper=get_guardrail_error_mapper,
            request_options=request_options,
        )

    async def list_guardrails(
        self,
        *,
        guardrail_identifier: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGuardrailsResponse, ListGuardrailsErrorBody]:
        """Lists details about all the guardrails in an account. To list the DRAFT version of all your guardrails, don't
        specify the guardrailIdentifier field. To list all versions of a guardrail, specify the ARN of the guardrail in
        the guardrailIdentifier field. You can set the maximum number of results to return in a response in the
        maxResults field. If there are more results than the number you set, the response returns a nextToken that you
        can send in another ListGuardrails request to see the next batch of results.

        Args:
            guardrail_identifier: The unique identifier of the guardrail. This can be an ID or the ARN.
            max_results: The maximum number of results to return in the response.
            next_token: If there are more results than were returned in the response, the response returns a nextToken
                that you can send in another ListGuardrails request to see the next batch of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/guardrails"),
            query_params=[
                param[str | None]("guardrailIdentifier", guardrail_identifier),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGuardrailsResponse],
            error_mapper=list_guardrails_error_mapper,
            request_options=request_options,
        )

    async def update_guardrail(
        self,
        guardrail_identifier: str,
        *,
        body: GuardrailsRequestUpdateGuardrail | GuardrailsRequestUpdateGuardrailDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGuardrailResponse, UpdateGuardrailErrorBody]:
        """Updates a guardrail with the values you specify. Specify a name and optional description. Specify messages
        for when the guardrail successfully blocks a prompt or a model response in the blockedInputMessaging and
        blockedOutputsMessaging fields. Specify topics for the guardrail to deny in the topicPolicyConfig object. Each
        GuardrailTopicConfig object in the topicsConfig list pertains to one topic. Give a name and description so that
        the guardrail can properly identify the topic. Specify DENY in the type field. (Optional) Provide up to five
        prompts that you would categorize as belonging to the topic in the examples list. Specify filter strengths for
        the harmful categories defined in Amazon Bedrock in the contentPolicyConfig object. Each
        GuardrailContentFilterConfig object in the filtersConfig list pertains to a harmful category. For more
        information, see Content filters. For more information about the fields in a content filter, see
        GuardrailContentFilterConfig. Specify the category in the type field. Specify the strength of the filter for
        prompts in the inputStrength field and for model responses in the strength field of the
        GuardrailContentFilterConfig. (Optional) For security, incl

        Args:
            guardrail_identifier: The unique identifier of the guardrail. This can be an ID or the ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/guardrails/{guardrailIdentifier}"
            ),
            path_params=[param[str]("guardrailIdentifier", guardrail_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GuardrailsRequestUpdateGuardrail | GuardrailsRequestUpdateGuardrailDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateGuardrailResponse],
            error_mapper=update_guardrail_error_mapper,
            request_options=request_options,
        )
