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
from ..errors.create_prompt_error import CreatePromptErrorBody, create_prompt_error_mapper
from ..errors.delete_prompt_error import DeletePromptErrorBody, delete_prompt_error_mapper
from ..errors.get_prompt_error import GetPromptErrorBody, get_prompt_error_mapper
from ..errors.list_prompts_error import ListPromptsErrorBody, list_prompts_error_mapper
from ..errors.update_prompt_error import UpdatePromptErrorBody, update_prompt_error_mapper
from ..models.create_prompt_response import CreatePromptResponse
from ..models.delete_prompt_response import DeletePromptResponse
from ..models.enums.included_data import IncludedDataOrStr
from ..models.get_prompt_response import GetPromptResponse
from ..models.list_prompts_response import ListPromptsResponse
from ..models.prompts_request import PromptsRequest, PromptsRequestDict
from ..models.prompts_request_update_prompt import PromptsRequestUpdatePrompt, PromptsRequestUpdatePromptDict
from ..models.update_prompt_response import UpdatePromptResponse
from ..server.server import Server


class Prompts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PromptsWithRawResponse(client, server, auth)

    def create_prompt(
        self,
        *,
        body: PromptsRequest | PromptsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePromptResponse:
        """Creates a prompt in your prompt library that you can add to a flow. For more information, see Prompt
        management in Amazon Bedrock, Create a prompt using Prompt management and Prompt flows in Amazon Bedrock in the
        Amazon Bedrock User Guide.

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
        return unwrap(self._with_raw_response.create_prompt(body=body, request_options=request_options))

    def delete_prompt(
        self,
        prompt_identifier: str,
        *,
        prompt_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeletePromptResponse:
        """Deletes a prompt or a version of it, depending on whether you include the promptVersion field or not. For
        more information, see Delete prompts from the Prompt management tool and Delete a version of a prompt from the
        Prompt management tool in the Amazon Bedrock User Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt.
            prompt_version: The version of the prompt to delete. To delete the prompt, omit this field.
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
            self._with_raw_response.delete_prompt(
                prompt_identifier, prompt_version=prompt_version, request_options=request_options
            ),
        )

    def get_prompt(
        self,
        prompt_identifier: str,
        *,
        prompt_version: str | None = None,
        included_data: IncludedDataOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPromptResponse:
        """Retrieves information about the working draft (DRAFT version) of a prompt or a version of it, depending on
        whether you include the promptVersion field or not. For more information, see View information about prompts
        using Prompt management and View information about a version of your prompt in the Amazon Bedrock User Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt.
            prompt_version: The version of the prompt about which you want to retrieve information. Omit this field to
                return information about the working draft of the prompt.
            included_data: Controls the scope of data returned. Set to METADATA_ONLY to return only resource metadata.
                Set to ALL_DATA or omit this field to return the full response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_prompt(
                prompt_identifier,
                prompt_version=prompt_version,
                included_data=included_data,
                request_options=request_options,
            ),
        )

    def list_prompts(
        self,
        *,
        prompt_identifier: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPromptsResponse:
        """Returns either information about the working draft (DRAFT version) of each prompt in an account, or
        information about of all versions of a prompt, depending on whether you include the promptIdentifier field or
        not. For more information, see View information about prompts using Prompt management in the Amazon Bedrock User
        Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt for whose versions you want to return information.
                Omit this field to list information about all prompts in an account.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_prompts(
                prompt_identifier=prompt_identifier,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def update_prompt(
        self,
        prompt_identifier: str,
        *,
        body: PromptsRequestUpdatePrompt | PromptsRequestUpdatePromptDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePromptResponse:
        """Modifies a prompt in your prompt library. Include both fields that you want to keep and fields that you want
        to replace. For more information, see Prompt management in Amazon Bedrock and Edit prompts in your prompt
        library in the Amazon Bedrock User Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_prompt(prompt_identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> PromptsWithRawResponse:
        return self._with_raw_response


class AsyncPrompts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPromptsWithRawResponse(client, server, auth)

    async def create_prompt(
        self,
        *,
        body: PromptsRequest | PromptsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePromptResponse:
        """Creates a prompt in your prompt library that you can add to a flow. For more information, see Prompt
        management in Amazon Bedrock, Create a prompt using Prompt management and Prompt flows in Amazon Bedrock in the
        Amazon Bedrock User Guide.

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
        return unwrap(await self._with_raw_response.create_prompt(body=body, request_options=request_options))

    async def delete_prompt(
        self,
        prompt_identifier: str,
        *,
        prompt_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeletePromptResponse:
        """Deletes a prompt or a version of it, depending on whether you include the promptVersion field or not. For
        more information, see Delete prompts from the Prompt management tool and Delete a version of a prompt from the
        Prompt management tool in the Amazon Bedrock User Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt.
            prompt_version: The version of the prompt to delete. To delete the prompt, omit this field.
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
            await self._with_raw_response.delete_prompt(
                prompt_identifier, prompt_version=prompt_version, request_options=request_options
            ),
        )

    async def get_prompt(
        self,
        prompt_identifier: str,
        *,
        prompt_version: str | None = None,
        included_data: IncludedDataOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPromptResponse:
        """Retrieves information about the working draft (DRAFT version) of a prompt or a version of it, depending on
        whether you include the promptVersion field or not. For more information, see View information about prompts
        using Prompt management and View information about a version of your prompt in the Amazon Bedrock User Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt.
            prompt_version: The version of the prompt about which you want to retrieve information. Omit this field to
                return information about the working draft of the prompt.
            included_data: Controls the scope of data returned. Set to METADATA_ONLY to return only resource metadata.
                Set to ALL_DATA or omit this field to return the full response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_prompt(
                prompt_identifier,
                prompt_version=prompt_version,
                included_data=included_data,
                request_options=request_options,
            ),
        )

    async def list_prompts(
        self,
        *,
        prompt_identifier: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPromptsResponse:
        """Returns either information about the working draft (DRAFT version) of each prompt in an account, or
        information about of all versions of a prompt, depending on whether you include the promptIdentifier field or
        not. For more information, see View information about prompts using Prompt management in the Amazon Bedrock User
        Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt for whose versions you want to return information.
                Omit this field to list information about all prompts in an account.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_prompts(
                prompt_identifier=prompt_identifier,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def update_prompt(
        self,
        prompt_identifier: str,
        *,
        body: PromptsRequestUpdatePrompt | PromptsRequestUpdatePromptDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePromptResponse:
        """Modifies a prompt in your prompt library. Include both fields that you want to keep and fields that you want
        to replace. For more information, see Prompt management in Amazon Bedrock and Edit prompts in your prompt
        library in the Amazon Bedrock User Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_prompt(prompt_identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPromptsWithRawResponse:
        return self._with_raw_response


class PromptsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_prompt(
        self,
        *,
        body: PromptsRequest | PromptsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePromptResponse, CreatePromptErrorBody]:
        """Creates a prompt in your prompt library that you can add to a flow. For more information, see Prompt
        management in Amazon Bedrock, Create a prompt using Prompt management and Prompt flows in Amazon Bedrock in the
        Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/prompts/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PromptsRequest | PromptsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePromptResponse],
            error_mapper=create_prompt_error_mapper,
            request_options=request_options,
        )

    def delete_prompt(
        self,
        prompt_identifier: str,
        *,
        prompt_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePromptResponse, DeletePromptErrorBody]:
        """Deletes a prompt or a version of it, depending on whether you include the promptVersion field or not. For
        more information, see Delete prompts from the Prompt management tool and Delete a version of a prompt from the
        Prompt management tool in the Amazon Bedrock User Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt.
            prompt_version: The version of the prompt to delete. To delete the prompt, omit this field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/prompts/{promptIdentifier}/"),
            path_params=[param[str]("promptIdentifier", prompt_identifier)],
            query_params=[param[str | None]("promptVersion", prompt_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePromptResponse],
            error_mapper=delete_prompt_error_mapper,
            request_options=request_options,
        )

    def get_prompt(
        self,
        prompt_identifier: str,
        *,
        prompt_version: str | None = None,
        included_data: IncludedDataOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPromptResponse, GetPromptErrorBody]:
        """Retrieves information about the working draft (DRAFT version) of a prompt or a version of it, depending on
        whether you include the promptVersion field or not. For more information, see View information about prompts
        using Prompt management and View information about a version of your prompt in the Amazon Bedrock User Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt.
            prompt_version: The version of the prompt about which you want to retrieve information. Omit this field to
                return information about the working draft of the prompt.
            included_data: Controls the scope of data returned. Set to METADATA_ONLY to return only resource metadata.
                Set to ALL_DATA or omit this field to return the full response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/prompts/{promptIdentifier}/"),
            path_params=[param[str]("promptIdentifier", prompt_identifier)],
            query_params=[
                param[str | None]("promptVersion", prompt_version),
                param[IncludedDataOrStr | None]("includedData", included_data),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPromptResponse],
            error_mapper=get_prompt_error_mapper,
            request_options=request_options,
        )

    def list_prompts(
        self,
        *,
        prompt_identifier: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPromptsResponse, ListPromptsErrorBody]:
        """Returns either information about the working draft (DRAFT version) of each prompt in an account, or
        information about of all versions of a prompt, depending on whether you include the promptIdentifier field or
        not. For more information, see View information about prompts using Prompt management in the Amazon Bedrock User
        Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt for whose versions you want to return information.
                Omit this field to list information about all prompts in an account.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/prompts/"),
            query_params=[
                param[str | None]("promptIdentifier", prompt_identifier),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPromptsResponse],
            error_mapper=list_prompts_error_mapper,
            request_options=request_options,
        )

    def update_prompt(
        self,
        prompt_identifier: str,
        *,
        body: PromptsRequestUpdatePrompt | PromptsRequestUpdatePromptDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePromptResponse, UpdatePromptErrorBody]:
        """Modifies a prompt in your prompt library. Include both fields that you want to keep and fields that you want
        to replace. For more information, see Prompt management in Amazon Bedrock and Edit prompts in your prompt
        library in the Amazon Bedrock User Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/prompts/{promptIdentifier}/"),
            path_params=[param[str]("promptIdentifier", prompt_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PromptsRequestUpdatePrompt | PromptsRequestUpdatePromptDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePromptResponse],
            error_mapper=update_prompt_error_mapper,
            request_options=request_options,
        )


class AsyncPromptsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_prompt(
        self,
        *,
        body: PromptsRequest | PromptsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePromptResponse, CreatePromptErrorBody]:
        """Creates a prompt in your prompt library that you can add to a flow. For more information, see Prompt
        management in Amazon Bedrock, Create a prompt using Prompt management and Prompt flows in Amazon Bedrock in the
        Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/prompts/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PromptsRequest | PromptsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePromptResponse],
            error_mapper=create_prompt_error_mapper,
            request_options=request_options,
        )

    async def delete_prompt(
        self,
        prompt_identifier: str,
        *,
        prompt_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePromptResponse, DeletePromptErrorBody]:
        """Deletes a prompt or a version of it, depending on whether you include the promptVersion field or not. For
        more information, see Delete prompts from the Prompt management tool and Delete a version of a prompt from the
        Prompt management tool in the Amazon Bedrock User Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt.
            prompt_version: The version of the prompt to delete. To delete the prompt, omit this field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/prompts/{promptIdentifier}/"),
            path_params=[param[str]("promptIdentifier", prompt_identifier)],
            query_params=[param[str | None]("promptVersion", prompt_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePromptResponse],
            error_mapper=delete_prompt_error_mapper,
            request_options=request_options,
        )

    async def get_prompt(
        self,
        prompt_identifier: str,
        *,
        prompt_version: str | None = None,
        included_data: IncludedDataOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPromptResponse, GetPromptErrorBody]:
        """Retrieves information about the working draft (DRAFT version) of a prompt or a version of it, depending on
        whether you include the promptVersion field or not. For more information, see View information about prompts
        using Prompt management and View information about a version of your prompt in the Amazon Bedrock User Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt.
            prompt_version: The version of the prompt about which you want to retrieve information. Omit this field to
                return information about the working draft of the prompt.
            included_data: Controls the scope of data returned. Set to METADATA_ONLY to return only resource metadata.
                Set to ALL_DATA or omit this field to return the full response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/prompts/{promptIdentifier}/"),
            path_params=[param[str]("promptIdentifier", prompt_identifier)],
            query_params=[
                param[str | None]("promptVersion", prompt_version),
                param[IncludedDataOrStr | None]("includedData", included_data),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPromptResponse],
            error_mapper=get_prompt_error_mapper,
            request_options=request_options,
        )

    async def list_prompts(
        self,
        *,
        prompt_identifier: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPromptsResponse, ListPromptsErrorBody]:
        """Returns either information about the working draft (DRAFT version) of each prompt in an account, or
        information about of all versions of a prompt, depending on whether you include the promptIdentifier field or
        not. For more information, see View information about prompts using Prompt management in the Amazon Bedrock User
        Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt for whose versions you want to return information.
                Omit this field to list information about all prompts in an account.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/prompts/"),
            query_params=[
                param[str | None]("promptIdentifier", prompt_identifier),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPromptsResponse],
            error_mapper=list_prompts_error_mapper,
            request_options=request_options,
        )

    async def update_prompt(
        self,
        prompt_identifier: str,
        *,
        body: PromptsRequestUpdatePrompt | PromptsRequestUpdatePromptDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePromptResponse, UpdatePromptErrorBody]:
        """Modifies a prompt in your prompt library. Include both fields that you want to keep and fields that you want
        to replace. For more information, see Prompt management in Amazon Bedrock and Edit prompts in your prompt
        library in the Amazon Bedrock User Guide.

        Args:
            prompt_identifier: The unique identifier of the prompt.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/prompts/{promptIdentifier}/"),
            path_params=[param[str]("promptIdentifier", prompt_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PromptsRequestUpdatePrompt | PromptsRequestUpdatePromptDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePromptResponse],
            error_mapper=update_prompt_error_mapper,
            request_options=request_options,
        )
