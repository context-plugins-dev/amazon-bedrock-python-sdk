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
from ..errors.converse_error import ConverseErrorBody, converse_error_mapper
from ..errors.converse_stream_error import ConverseStreamErrorBody, converse_stream_error_mapper
from ..models.converse_response import ConverseResponse
from ..models.converse_stream_response import ConverseStreamResponse
from ..models.model_converse_request import ModelConverseRequest, ModelConverseRequestDict
from ..models.model_converse_stream_request import ModelConverseStreamRequest, ModelConverseStreamRequestDict
from ..server.server import Server


class Converse:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConverseWithRawResponse(client, server, auth)

    def converse(
        self,
        model_id: str,
        *,
        body: ModelConverseRequest | ModelConverseRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ConverseResponse:
        """Sends messages to the specified Amazon Bedrock model. Converse provides a consistent interface that works
        with all models that support messages. This allows you to write code once and use it with different models. If a
        model has unique inference parameters, you can also pass those unique parameters to the model. Amazon Bedrock
        doesn't store any text, images, or documents that you provide as content. The data is only used to generate the
        response. You can submit a prompt by including it in the messages field, specifying the modelId of a foundation
        model or inference profile to run inference on it, and including any other fields that are relevant to your use
        case. You can also submit a prompt from Prompt management by specifying the ARN of the prompt version and
        including a map of variables to values in the promptVariables field. You can append more messages to the prompt
        by using the messages field. If you use a prompt from Prompt management, you can't include the following fields
        in the request: additionalModelRequestFields, inferenceConfig, system, or toolConfig. Instead, these fields must
        be defined through Prompt management. For more information, see Use a prompt from Prompt man

        Args:
            model_id: Specifies the model or throughput with which to run inference, or the prompt resource to use in
                inference. The value depends on the resource that you use: If you use a base model, specify the model ID
                or its ARN. For a list of model IDs for base models, see Amazon Bedrock base model IDs (on-demand
                throughput) in the Amazon Bedrock User Guide. If you use an inference profile, specify the inference
                profile ID or its ARN. For a list of inference profile IDs, see Supported Regions and models for
                cross-region inference in the Amazon Bedrock User Guide. If you use a provisioned model, specify the AR
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ModelErrorException ModelNotReadyException;
                ThrottlingException ModelTimeoutException ResourceNotFoundException ServiceUnavailableException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ModelTimeoutException | ModelErrorException | ModelNotReadyException |
                InternalServerException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.converse(model_id, body=body, request_options=request_options))

    def converse_stream(
        self,
        model_id: str,
        *,
        body: ModelConverseStreamRequest | ModelConverseStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ConverseStreamResponse:
        """Sends messages to the specified Amazon Bedrock model and returns the response in a stream. ConverseStream
        provides a consistent API that works with all Amazon Bedrock models that support messages. This allows you to
        write code once and use it with different models. Should a model have unique inference parameters, you can also
        pass those unique parameters to the model. To find out if a model supports streaming, call GetFoundationModel
        and check the responseStreamingSupported field in the response. The CLI doesn't support streaming operations in
        Amazon Bedrock, including ConverseStream. Amazon Bedrock doesn't store any text, images, or documents that you
        provide as content. The data is only used to generate the response. You can submit a prompt by including it in
        the messages field, specifying the modelId of a foundation model or inference profile to run inference on it,
        and including any other fields that are relevant to your use case. You can also submit a prompt from Prompt
        management by specifying the ARN of the prompt version and including a map of variables to values in the
        promptVariables field. You can append more messages to the prompt by using the messages field. If you use

        Args:
            model_id: Specifies the model or throughput with which to run inference, or the prompt resource to use in
                inference. The value depends on the resource that you use: If you use a base model, specify the model ID
                or its ARN. For a list of model IDs for base models, see Amazon Bedrock base model IDs (on-demand
                throughput) in the Amazon Bedrock User Guide. If you use an inference profile, specify the inference
                profile ID or its ARN. For a list of inference profile IDs, see Supported Regions and models for
                cross-region inference in the Amazon Bedrock User Guide. If you use a provisioned model, specify the AR
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ModelErrorException ModelNotReadyException;
                ThrottlingException ModelTimeoutException ResourceNotFoundException ServiceUnavailableException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ModelTimeoutException | ModelErrorException | ModelNotReadyException |
                InternalServerException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.converse_stream(model_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ConverseWithRawResponse:
        return self._with_raw_response


class AsyncConverse:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConverseWithRawResponse(client, server, auth)

    async def converse(
        self,
        model_id: str,
        *,
        body: ModelConverseRequest | ModelConverseRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ConverseResponse:
        """Sends messages to the specified Amazon Bedrock model. Converse provides a consistent interface that works
        with all models that support messages. This allows you to write code once and use it with different models. If a
        model has unique inference parameters, you can also pass those unique parameters to the model. Amazon Bedrock
        doesn't store any text, images, or documents that you provide as content. The data is only used to generate the
        response. You can submit a prompt by including it in the messages field, specifying the modelId of a foundation
        model or inference profile to run inference on it, and including any other fields that are relevant to your use
        case. You can also submit a prompt from Prompt management by specifying the ARN of the prompt version and
        including a map of variables to values in the promptVariables field. You can append more messages to the prompt
        by using the messages field. If you use a prompt from Prompt management, you can't include the following fields
        in the request: additionalModelRequestFields, inferenceConfig, system, or toolConfig. Instead, these fields must
        be defined through Prompt management. For more information, see Use a prompt from Prompt man

        Args:
            model_id: Specifies the model or throughput with which to run inference, or the prompt resource to use in
                inference. The value depends on the resource that you use: If you use a base model, specify the model ID
                or its ARN. For a list of model IDs for base models, see Amazon Bedrock base model IDs (on-demand
                throughput) in the Amazon Bedrock User Guide. If you use an inference profile, specify the inference
                profile ID or its ARN. For a list of inference profile IDs, see Supported Regions and models for
                cross-region inference in the Amazon Bedrock User Guide. If you use a provisioned model, specify the AR
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ModelErrorException ModelNotReadyException;
                ThrottlingException ModelTimeoutException ResourceNotFoundException ServiceUnavailableException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ModelTimeoutException | ModelErrorException | ModelNotReadyException |
                InternalServerException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.converse(model_id, body=body, request_options=request_options))

    async def converse_stream(
        self,
        model_id: str,
        *,
        body: ModelConverseStreamRequest | ModelConverseStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ConverseStreamResponse:
        """Sends messages to the specified Amazon Bedrock model and returns the response in a stream. ConverseStream
        provides a consistent API that works with all Amazon Bedrock models that support messages. This allows you to
        write code once and use it with different models. Should a model have unique inference parameters, you can also
        pass those unique parameters to the model. To find out if a model supports streaming, call GetFoundationModel
        and check the responseStreamingSupported field in the response. The CLI doesn't support streaming operations in
        Amazon Bedrock, including ConverseStream. Amazon Bedrock doesn't store any text, images, or documents that you
        provide as content. The data is only used to generate the response. You can submit a prompt by including it in
        the messages field, specifying the modelId of a foundation model or inference profile to run inference on it,
        and including any other fields that are relevant to your use case. You can also submit a prompt from Prompt
        management by specifying the ARN of the prompt version and including a map of variables to values in the
        promptVariables field. You can append more messages to the prompt by using the messages field. If you use

        Args:
            model_id: Specifies the model or throughput with which to run inference, or the prompt resource to use in
                inference. The value depends on the resource that you use: If you use a base model, specify the model ID
                or its ARN. For a list of model IDs for base models, see Amazon Bedrock base model IDs (on-demand
                throughput) in the Amazon Bedrock User Guide. If you use an inference profile, specify the inference
                profile ID or its ARN. For a list of inference profile IDs, see Supported Regions and models for
                cross-region inference in the Amazon Bedrock User Guide. If you use a provisioned model, specify the AR
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ModelErrorException ModelNotReadyException;
                ThrottlingException ModelTimeoutException ResourceNotFoundException ServiceUnavailableException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ModelTimeoutException | ModelErrorException | ModelNotReadyException |
                InternalServerException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.converse_stream(model_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncConverseWithRawResponse:
        return self._with_raw_response


class ConverseWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def converse(
        self,
        model_id: str,
        *,
        body: ModelConverseRequest | ModelConverseRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ConverseResponse, ConverseErrorBody]:
        """Sends messages to the specified Amazon Bedrock model. Converse provides a consistent interface that works
        with all models that support messages. This allows you to write code once and use it with different models. If a
        model has unique inference parameters, you can also pass those unique parameters to the model. Amazon Bedrock
        doesn't store any text, images, or documents that you provide as content. The data is only used to generate the
        response. You can submit a prompt by including it in the messages field, specifying the modelId of a foundation
        model or inference profile to run inference on it, and including any other fields that are relevant to your use
        case. You can also submit a prompt from Prompt management by specifying the ARN of the prompt version and
        including a map of variables to values in the promptVariables field. You can append more messages to the prompt
        by using the messages field. If you use a prompt from Prompt management, you can't include the following fields
        in the request: additionalModelRequestFields, inferenceConfig, system, or toolConfig. Instead, these fields must
        be defined through Prompt management. For more information, see Use a prompt from Prompt man

        Args:
            model_id: Specifies the model or throughput with which to run inference, or the prompt resource to use in
                inference. The value depends on the resource that you use: If you use a base model, specify the model ID
                or its ARN. For a list of model IDs for base models, see Amazon Bedrock base model IDs (on-demand
                throughput) in the Amazon Bedrock User Guide. If you use an inference profile, specify the inference
                profile ID or its ARN. For a list of inference profile IDs, see Supported Regions and models for
                cross-region inference in the Amazon Bedrock User Guide. If you use a provisioned model, specify the AR
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api("/model/{modelId}/converse"),
            path_params=[param[str]("modelId", model_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ModelConverseRequest | ModelConverseRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ConverseResponse],
            error_mapper=converse_error_mapper,
            request_options=request_options,
        )

    def converse_stream(
        self,
        model_id: str,
        *,
        body: ModelConverseStreamRequest | ModelConverseStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ConverseStreamResponse, ConverseStreamErrorBody]:
        """Sends messages to the specified Amazon Bedrock model and returns the response in a stream. ConverseStream
        provides a consistent API that works with all Amazon Bedrock models that support messages. This allows you to
        write code once and use it with different models. Should a model have unique inference parameters, you can also
        pass those unique parameters to the model. To find out if a model supports streaming, call GetFoundationModel
        and check the responseStreamingSupported field in the response. The CLI doesn't support streaming operations in
        Amazon Bedrock, including ConverseStream. Amazon Bedrock doesn't store any text, images, or documents that you
        provide as content. The data is only used to generate the response. You can submit a prompt by including it in
        the messages field, specifying the modelId of a foundation model or inference profile to run inference on it,
        and including any other fields that are relevant to your use case. You can also submit a prompt from Prompt
        management by specifying the ARN of the prompt version and including a map of variables to values in the
        promptVariables field. You can append more messages to the prompt by using the messages field. If you use

        Args:
            model_id: Specifies the model or throughput with which to run inference, or the prompt resource to use in
                inference. The value depends on the resource that you use: If you use a base model, specify the model ID
                or its ARN. For a list of model IDs for base models, see Amazon Bedrock base model IDs (on-demand
                throughput) in the Amazon Bedrock User Guide. If you use an inference profile, specify the inference
                profile ID or its ARN. For a list of inference profile IDs, see Supported Regions and models for
                cross-region inference in the Amazon Bedrock User Guide. If you use a provisioned model, specify the AR
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api("/model/{modelId}/converse-stream"),
            path_params=[param[str]("modelId", model_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ModelConverseStreamRequest | ModelConverseStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ConverseStreamResponse],
            error_mapper=converse_stream_error_mapper,
            request_options=request_options,
        )


class AsyncConverseWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def converse(
        self,
        model_id: str,
        *,
        body: ModelConverseRequest | ModelConverseRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ConverseResponse, ConverseErrorBody]:
        """Sends messages to the specified Amazon Bedrock model. Converse provides a consistent interface that works
        with all models that support messages. This allows you to write code once and use it with different models. If a
        model has unique inference parameters, you can also pass those unique parameters to the model. Amazon Bedrock
        doesn't store any text, images, or documents that you provide as content. The data is only used to generate the
        response. You can submit a prompt by including it in the messages field, specifying the modelId of a foundation
        model or inference profile to run inference on it, and including any other fields that are relevant to your use
        case. You can also submit a prompt from Prompt management by specifying the ARN of the prompt version and
        including a map of variables to values in the promptVariables field. You can append more messages to the prompt
        by using the messages field. If you use a prompt from Prompt management, you can't include the following fields
        in the request: additionalModelRequestFields, inferenceConfig, system, or toolConfig. Instead, these fields must
        be defined through Prompt management. For more information, see Use a prompt from Prompt man

        Args:
            model_id: Specifies the model or throughput with which to run inference, or the prompt resource to use in
                inference. The value depends on the resource that you use: If you use a base model, specify the model ID
                or its ARN. For a list of model IDs for base models, see Amazon Bedrock base model IDs (on-demand
                throughput) in the Amazon Bedrock User Guide. If you use an inference profile, specify the inference
                profile ID or its ARN. For a list of inference profile IDs, see Supported Regions and models for
                cross-region inference in the Amazon Bedrock User Guide. If you use a provisioned model, specify the AR
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api("/model/{modelId}/converse"),
            path_params=[param[str]("modelId", model_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ModelConverseRequest | ModelConverseRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ConverseResponse],
            error_mapper=converse_error_mapper,
            request_options=request_options,
        )

    async def converse_stream(
        self,
        model_id: str,
        *,
        body: ModelConverseStreamRequest | ModelConverseStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ConverseStreamResponse, ConverseStreamErrorBody]:
        """Sends messages to the specified Amazon Bedrock model and returns the response in a stream. ConverseStream
        provides a consistent API that works with all Amazon Bedrock models that support messages. This allows you to
        write code once and use it with different models. Should a model have unique inference parameters, you can also
        pass those unique parameters to the model. To find out if a model supports streaming, call GetFoundationModel
        and check the responseStreamingSupported field in the response. The CLI doesn't support streaming operations in
        Amazon Bedrock, including ConverseStream. Amazon Bedrock doesn't store any text, images, or documents that you
        provide as content. The data is only used to generate the response. You can submit a prompt by including it in
        the messages field, specifying the modelId of a foundation model or inference profile to run inference on it,
        and including any other fields that are relevant to your use case. You can also submit a prompt from Prompt
        management by specifying the ARN of the prompt version and including a map of variables to values in the
        promptVariables field. You can append more messages to the prompt by using the messages field. If you use

        Args:
            model_id: Specifies the model or throughput with which to run inference, or the prompt resource to use in
                inference. The value depends on the resource that you use: If you use a base model, specify the model ID
                or its ARN. For a list of model IDs for base models, see Amazon Bedrock base model IDs (on-demand
                throughput) in the Amazon Bedrock User Guide. If you use an inference profile, specify the inference
                profile ID or its ARN. For a list of inference profile IDs, see Supported Regions and models for
                cross-region inference in the Amazon Bedrock User Guide. If you use a provisioned model, specify the AR
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api("/model/{modelId}/converse-stream"),
            path_params=[param[str]("modelId", model_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ModelConverseStreamRequest | ModelConverseStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ConverseStreamResponse],
            error_mapper=converse_stream_error_mapper,
            request_options=request_options,
        )
