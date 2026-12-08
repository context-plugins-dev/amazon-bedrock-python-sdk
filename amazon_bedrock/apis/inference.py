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
from ..errors.invoke_model_error import InvokeModelErrorBody, invoke_model_error_mapper
from ..errors.invoke_model_with_response_stream_error import (
    InvokeModelWithResponseStreamErrorBody,
    invoke_model_with_response_stream_error_mapper,
)
from ..models.enums.x_amzn_bedrock_performance_config_latency import XAmznBedrockPerformanceConfigLatencyOrStr
from ..models.enums.x_amzn_bedrock_service_tier import XAmznBedrockServiceTierOrStr
from ..models.enums.x_amzn_bedrock_trace import XAmznBedrockTraceOrStr
from ..models.invoke_model_response import InvokeModelResponse
from ..models.invoke_model_with_response_stream_response import InvokeModelWithResponseStreamResponse
from ..server.server import Server


class Inference:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InferenceWithRawResponse(client, server, auth)

    def invoke_model(
        self,
        model_id: str,
        *,
        accept: str | None = None,
        x_amzn_bedrock_trace: XAmznBedrockTraceOrStr | None = None,
        x_amzn_bedrock_guardrail_identifier: str | None = None,
        x_amzn_bedrock_guardrail_version: str | None = None,
        x_amzn_bedrock_performance_config_latency: XAmznBedrockPerformanceConfigLatencyOrStr | None = None,
        x_amzn_bedrock_service_tier: XAmznBedrockServiceTierOrStr | None = None,
        x_amzn_bedrock_request_metadata: str | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InvokeModelResponse:
        """Invokes the specified Amazon Bedrock model to run inference using the prompt and inference parameters
        provided in the request body. You use model inference to generate text, images, and embeddings. For example
        code, see Invoke model code examples in the Amazon Bedrock User Guide. This operation requires permission for
        the bedrock:InvokeModel action. To deny all inference access to resources that you specify in the modelId field,
        you need to deny access to the bedrock:InvokeModel and bedrock:InvokeModelWithResponseStream actions. Doing this
        also denies access to the resource through the Converse API actions (Converse and ConverseStream). For more
        information see Deny access for inference on specific models. For troubleshooting some of the common errors you
        might encounter when using the InvokeModel API, see Troubleshooting Amazon Bedrock API Error Codes in the Amazon
        Bedrock User Guide

        Args:
            model_id: The unique identifier of the model to invoke to run inference. The modelId to provide depends on
                the type of model or throughput that you use: If you use a base model, specify the model ID or its ARN.
                For a list of model IDs for base models, see Amazon Bedrock base model IDs (on-demand throughput) in the
                Amazon Bedrock User Guide. If you use an inference profile, specify the inference profile ID or its ARN.
                For a list of inference profile IDs, see Supported Regions and models for cross-region inference in the
                Amazon Bedrock User Guide. If you use a provisioned model, specify the ARN of the Pro
            accept: The desired MIME type of the inference body in the response. The default value is application/json.
            x_amzn_bedrock_trace: Specifies whether to enable or disable the Bedrock trace. If enabled, you can see the
                full Bedrock trace.
            x_amzn_bedrock_guardrail_identifier: The unique identifier of the guardrail that you want to use. If you
                don't provide a value, no guardrail is applied to the invocation. An error will be thrown in the
                following situations. You don't provide a guardrail identifier but you specify the
                amazon-bedrock-guardrailConfig field in the request body. You enable the guardrail but the contentType
                isn't application/json. You provide a guardrail identifier, but guardrailVersion isn't specified.
            x_amzn_bedrock_guardrail_version: The version number for the guardrail. The value can also be DRAFT.
            x_amzn_bedrock_performance_config_latency: Model performance settings for the request.
            x_amzn_bedrock_service_tier: Specifies the processing tier type used for serving the request.
            x_amzn_bedrock_request_metadata: Key-value pairs that you can use to filter invocation logs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ModelErrorException ModelNotReadyException;
                ThrottlingException ModelTimeoutException ResourceNotFoundException ServiceQuotaExceededException;
                ValidationException ServiceUnavailableException ``error`` is ``ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ModelTimeoutException | ModelErrorException |
                ModelNotReadyException | InternalServerException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.invoke_model(
                model_id,
                accept=accept,
                x_amzn_bedrock_trace=x_amzn_bedrock_trace,
                x_amzn_bedrock_guardrail_identifier=x_amzn_bedrock_guardrail_identifier,
                x_amzn_bedrock_guardrail_version=x_amzn_bedrock_guardrail_version,
                x_amzn_bedrock_performance_config_latency=x_amzn_bedrock_performance_config_latency,
                x_amzn_bedrock_service_tier=x_amzn_bedrock_service_tier,
                x_amzn_bedrock_request_metadata=x_amzn_bedrock_request_metadata,
                body=body,
                request_options=request_options,
            ),
        )

    def invoke_model_with_response_stream(
        self,
        model_id: str,
        *,
        x_amzn_bedrock_accept: str | None = None,
        x_amzn_bedrock_trace: XAmznBedrockTraceOrStr | None = None,
        x_amzn_bedrock_guardrail_identifier: str | None = None,
        x_amzn_bedrock_guardrail_version: str | None = None,
        x_amzn_bedrock_performance_config_latency: XAmznBedrockPerformanceConfigLatencyOrStr | None = None,
        x_amzn_bedrock_service_tier: XAmznBedrockServiceTierOrStr | None = None,
        x_amzn_bedrock_request_metadata: str | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InvokeModelWithResponseStreamResponse:
        """Invoke the specified Amazon Bedrock model to run inference using the prompt and inference parameters provided
        in the request body. The response is returned in a stream. To see if a model supports streaming, call
        GetFoundationModel and check the responseStreamingSupported field in the response. The CLI doesn't support
        streaming operations in Amazon Bedrock, including InvokeModelWithResponseStream. For example code, see Invoke
        model with streaming code example in the Amazon Bedrock User Guide. This operation requires permissions to
        perform the bedrock:InvokeModelWithResponseStream action. To deny all inference access to resources that you
        specify in the modelId field, you need to deny access to the bedrock:InvokeModel and
        bedrock:InvokeModelWithResponseStream actions. Doing this also denies access to the resource through the
        Converse API actions (Converse and ConverseStream). For more information see Deny access for inference on
        specific models. For troubleshooting some of the common errors you might encounter when using the
        InvokeModelWithResponseStream API, see Troubleshooting Amazon Bedrock API Error Codes in the Amazon Bedrock User
        Guide

        Args:
            model_id: The unique identifier of the model to invoke to run inference. The modelId to provide depends on
                the type of model or throughput that you use: If you use a base model, specify the model ID or its ARN.
                For a list of model IDs for base models, see Amazon Bedrock base model IDs (on-demand throughput) in the
                Amazon Bedrock User Guide. If you use an inference profile, specify the inference profile ID or its ARN.
                For a list of inference profile IDs, see Supported Regions and models for cross-region inference in the
                Amazon Bedrock User Guide. If you use a provisioned model, specify the ARN of the Pro
            x_amzn_bedrock_accept: The desired MIME type of the inference body in the response. The default value is
                application/json.
            x_amzn_bedrock_trace: Specifies whether to enable or disable the Bedrock trace. If enabled, you can see the
                full Bedrock trace.
            x_amzn_bedrock_guardrail_identifier: The unique identifier of the guardrail that you want to use. If you
                don't provide a value, no guardrail is applied to the invocation. An error is thrown in the following
                situations. You don't provide a guardrail identifier but you specify the amazon-bedrock-guardrailConfig
                field in the request body. You enable the guardrail but the contentType isn't application/json. You
                provide a guardrail identifier, but guardrailVersion isn't specified.
            x_amzn_bedrock_guardrail_version: The version number for the guardrail. The value can also be DRAFT.
            x_amzn_bedrock_performance_config_latency: Model performance settings for the request.
            x_amzn_bedrock_service_tier: Specifies the processing tier type used for serving the request.
            x_amzn_bedrock_request_metadata: Key-value pairs that you can use to filter invocation logs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ModelErrorException; ModelStreamErrorException
                ModelNotReadyException; ThrottlingException ModelTimeoutException ResourceNotFoundException
                ServiceQuotaExceededException; ValidationException ServiceUnavailableException ``error`` is
                ``ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ModelTimeoutException | ModelErrorException | ModelNotReadyException | InternalServerException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.invoke_model_with_response_stream(
                model_id,
                x_amzn_bedrock_accept=x_amzn_bedrock_accept,
                x_amzn_bedrock_trace=x_amzn_bedrock_trace,
                x_amzn_bedrock_guardrail_identifier=x_amzn_bedrock_guardrail_identifier,
                x_amzn_bedrock_guardrail_version=x_amzn_bedrock_guardrail_version,
                x_amzn_bedrock_performance_config_latency=x_amzn_bedrock_performance_config_latency,
                x_amzn_bedrock_service_tier=x_amzn_bedrock_service_tier,
                x_amzn_bedrock_request_metadata=x_amzn_bedrock_request_metadata,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> InferenceWithRawResponse:
        return self._with_raw_response


class AsyncInference:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInferenceWithRawResponse(client, server, auth)

    async def invoke_model(
        self,
        model_id: str,
        *,
        accept: str | None = None,
        x_amzn_bedrock_trace: XAmznBedrockTraceOrStr | None = None,
        x_amzn_bedrock_guardrail_identifier: str | None = None,
        x_amzn_bedrock_guardrail_version: str | None = None,
        x_amzn_bedrock_performance_config_latency: XAmznBedrockPerformanceConfigLatencyOrStr | None = None,
        x_amzn_bedrock_service_tier: XAmznBedrockServiceTierOrStr | None = None,
        x_amzn_bedrock_request_metadata: str | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InvokeModelResponse:
        """Invokes the specified Amazon Bedrock model to run inference using the prompt and inference parameters
        provided in the request body. You use model inference to generate text, images, and embeddings. For example
        code, see Invoke model code examples in the Amazon Bedrock User Guide. This operation requires permission for
        the bedrock:InvokeModel action. To deny all inference access to resources that you specify in the modelId field,
        you need to deny access to the bedrock:InvokeModel and bedrock:InvokeModelWithResponseStream actions. Doing this
        also denies access to the resource through the Converse API actions (Converse and ConverseStream). For more
        information see Deny access for inference on specific models. For troubleshooting some of the common errors you
        might encounter when using the InvokeModel API, see Troubleshooting Amazon Bedrock API Error Codes in the Amazon
        Bedrock User Guide

        Args:
            model_id: The unique identifier of the model to invoke to run inference. The modelId to provide depends on
                the type of model or throughput that you use: If you use a base model, specify the model ID or its ARN.
                For a list of model IDs for base models, see Amazon Bedrock base model IDs (on-demand throughput) in the
                Amazon Bedrock User Guide. If you use an inference profile, specify the inference profile ID or its ARN.
                For a list of inference profile IDs, see Supported Regions and models for cross-region inference in the
                Amazon Bedrock User Guide. If you use a provisioned model, specify the ARN of the Pro
            accept: The desired MIME type of the inference body in the response. The default value is application/json.
            x_amzn_bedrock_trace: Specifies whether to enable or disable the Bedrock trace. If enabled, you can see the
                full Bedrock trace.
            x_amzn_bedrock_guardrail_identifier: The unique identifier of the guardrail that you want to use. If you
                don't provide a value, no guardrail is applied to the invocation. An error will be thrown in the
                following situations. You don't provide a guardrail identifier but you specify the
                amazon-bedrock-guardrailConfig field in the request body. You enable the guardrail but the contentType
                isn't application/json. You provide a guardrail identifier, but guardrailVersion isn't specified.
            x_amzn_bedrock_guardrail_version: The version number for the guardrail. The value can also be DRAFT.
            x_amzn_bedrock_performance_config_latency: Model performance settings for the request.
            x_amzn_bedrock_service_tier: Specifies the processing tier type used for serving the request.
            x_amzn_bedrock_request_metadata: Key-value pairs that you can use to filter invocation logs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ModelErrorException ModelNotReadyException;
                ThrottlingException ModelTimeoutException ResourceNotFoundException ServiceQuotaExceededException;
                ValidationException ServiceUnavailableException ``error`` is ``ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ModelTimeoutException | ModelErrorException |
                ModelNotReadyException | InternalServerException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.invoke_model(
                model_id,
                accept=accept,
                x_amzn_bedrock_trace=x_amzn_bedrock_trace,
                x_amzn_bedrock_guardrail_identifier=x_amzn_bedrock_guardrail_identifier,
                x_amzn_bedrock_guardrail_version=x_amzn_bedrock_guardrail_version,
                x_amzn_bedrock_performance_config_latency=x_amzn_bedrock_performance_config_latency,
                x_amzn_bedrock_service_tier=x_amzn_bedrock_service_tier,
                x_amzn_bedrock_request_metadata=x_amzn_bedrock_request_metadata,
                body=body,
                request_options=request_options,
            ),
        )

    async def invoke_model_with_response_stream(
        self,
        model_id: str,
        *,
        x_amzn_bedrock_accept: str | None = None,
        x_amzn_bedrock_trace: XAmznBedrockTraceOrStr | None = None,
        x_amzn_bedrock_guardrail_identifier: str | None = None,
        x_amzn_bedrock_guardrail_version: str | None = None,
        x_amzn_bedrock_performance_config_latency: XAmznBedrockPerformanceConfigLatencyOrStr | None = None,
        x_amzn_bedrock_service_tier: XAmznBedrockServiceTierOrStr | None = None,
        x_amzn_bedrock_request_metadata: str | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InvokeModelWithResponseStreamResponse:
        """Invoke the specified Amazon Bedrock model to run inference using the prompt and inference parameters provided
        in the request body. The response is returned in a stream. To see if a model supports streaming, call
        GetFoundationModel and check the responseStreamingSupported field in the response. The CLI doesn't support
        streaming operations in Amazon Bedrock, including InvokeModelWithResponseStream. For example code, see Invoke
        model with streaming code example in the Amazon Bedrock User Guide. This operation requires permissions to
        perform the bedrock:InvokeModelWithResponseStream action. To deny all inference access to resources that you
        specify in the modelId field, you need to deny access to the bedrock:InvokeModel and
        bedrock:InvokeModelWithResponseStream actions. Doing this also denies access to the resource through the
        Converse API actions (Converse and ConverseStream). For more information see Deny access for inference on
        specific models. For troubleshooting some of the common errors you might encounter when using the
        InvokeModelWithResponseStream API, see Troubleshooting Amazon Bedrock API Error Codes in the Amazon Bedrock User
        Guide

        Args:
            model_id: The unique identifier of the model to invoke to run inference. The modelId to provide depends on
                the type of model or throughput that you use: If you use a base model, specify the model ID or its ARN.
                For a list of model IDs for base models, see Amazon Bedrock base model IDs (on-demand throughput) in the
                Amazon Bedrock User Guide. If you use an inference profile, specify the inference profile ID or its ARN.
                For a list of inference profile IDs, see Supported Regions and models for cross-region inference in the
                Amazon Bedrock User Guide. If you use a provisioned model, specify the ARN of the Pro
            x_amzn_bedrock_accept: The desired MIME type of the inference body in the response. The default value is
                application/json.
            x_amzn_bedrock_trace: Specifies whether to enable or disable the Bedrock trace. If enabled, you can see the
                full Bedrock trace.
            x_amzn_bedrock_guardrail_identifier: The unique identifier of the guardrail that you want to use. If you
                don't provide a value, no guardrail is applied to the invocation. An error is thrown in the following
                situations. You don't provide a guardrail identifier but you specify the amazon-bedrock-guardrailConfig
                field in the request body. You enable the guardrail but the contentType isn't application/json. You
                provide a guardrail identifier, but guardrailVersion isn't specified.
            x_amzn_bedrock_guardrail_version: The version number for the guardrail. The value can also be DRAFT.
            x_amzn_bedrock_performance_config_latency: Model performance settings for the request.
            x_amzn_bedrock_service_tier: Specifies the processing tier type used for serving the request.
            x_amzn_bedrock_request_metadata: Key-value pairs that you can use to filter invocation logs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ModelErrorException; ModelStreamErrorException
                ModelNotReadyException; ThrottlingException ModelTimeoutException ResourceNotFoundException
                ServiceQuotaExceededException; ValidationException ServiceUnavailableException ``error`` is
                ``ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ModelTimeoutException | ModelErrorException | ModelNotReadyException | InternalServerException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.invoke_model_with_response_stream(
                model_id,
                x_amzn_bedrock_accept=x_amzn_bedrock_accept,
                x_amzn_bedrock_trace=x_amzn_bedrock_trace,
                x_amzn_bedrock_guardrail_identifier=x_amzn_bedrock_guardrail_identifier,
                x_amzn_bedrock_guardrail_version=x_amzn_bedrock_guardrail_version,
                x_amzn_bedrock_performance_config_latency=x_amzn_bedrock_performance_config_latency,
                x_amzn_bedrock_service_tier=x_amzn_bedrock_service_tier,
                x_amzn_bedrock_request_metadata=x_amzn_bedrock_request_metadata,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncInferenceWithRawResponse:
        return self._with_raw_response


class InferenceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def invoke_model(
        self,
        model_id: str,
        *,
        accept: str | None = None,
        x_amzn_bedrock_trace: XAmznBedrockTraceOrStr | None = None,
        x_amzn_bedrock_guardrail_identifier: str | None = None,
        x_amzn_bedrock_guardrail_version: str | None = None,
        x_amzn_bedrock_performance_config_latency: XAmznBedrockPerformanceConfigLatencyOrStr | None = None,
        x_amzn_bedrock_service_tier: XAmznBedrockServiceTierOrStr | None = None,
        x_amzn_bedrock_request_metadata: str | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeModelResponse, InvokeModelErrorBody]:
        """Invokes the specified Amazon Bedrock model to run inference using the prompt and inference parameters
        provided in the request body. You use model inference to generate text, images, and embeddings. For example
        code, see Invoke model code examples in the Amazon Bedrock User Guide. This operation requires permission for
        the bedrock:InvokeModel action. To deny all inference access to resources that you specify in the modelId field,
        you need to deny access to the bedrock:InvokeModel and bedrock:InvokeModelWithResponseStream actions. Doing this
        also denies access to the resource through the Converse API actions (Converse and ConverseStream). For more
        information see Deny access for inference on specific models. For troubleshooting some of the common errors you
        might encounter when using the InvokeModel API, see Troubleshooting Amazon Bedrock API Error Codes in the Amazon
        Bedrock User Guide

        Args:
            model_id: The unique identifier of the model to invoke to run inference. The modelId to provide depends on
                the type of model or throughput that you use: If you use a base model, specify the model ID or its ARN.
                For a list of model IDs for base models, see Amazon Bedrock base model IDs (on-demand throughput) in the
                Amazon Bedrock User Guide. If you use an inference profile, specify the inference profile ID or its ARN.
                For a list of inference profile IDs, see Supported Regions and models for cross-region inference in the
                Amazon Bedrock User Guide. If you use a provisioned model, specify the ARN of the Pro
            accept: The desired MIME type of the inference body in the response. The default value is application/json.
            x_amzn_bedrock_trace: Specifies whether to enable or disable the Bedrock trace. If enabled, you can see the
                full Bedrock trace.
            x_amzn_bedrock_guardrail_identifier: The unique identifier of the guardrail that you want to use. If you
                don't provide a value, no guardrail is applied to the invocation. An error will be thrown in the
                following situations. You don't provide a guardrail identifier but you specify the
                amazon-bedrock-guardrailConfig field in the request body. You enable the guardrail but the contentType
                isn't application/json. You provide a guardrail identifier, but guardrailVersion isn't specified.
            x_amzn_bedrock_guardrail_version: The version number for the guardrail. The value can also be DRAFT.
            x_amzn_bedrock_performance_config_latency: Model performance settings for the request.
            x_amzn_bedrock_service_tier: Specifies the processing tier type used for serving the request.
            x_amzn_bedrock_request_metadata: Key-value pairs that you can use to filter invocation logs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api("/model/{modelId}/invoke"),
            path_params=[param[str]("modelId", model_id)],
            headers=[
                param[str | None]("Accept", accept),
                param[XAmznBedrockTraceOrStr | None]("X-Amzn-Bedrock-Trace", x_amzn_bedrock_trace),
                param[str | None]("X-Amzn-Bedrock-GuardrailIdentifier", x_amzn_bedrock_guardrail_identifier),
                param[str | None]("X-Amzn-Bedrock-GuardrailVersion", x_amzn_bedrock_guardrail_version),
                param[XAmznBedrockPerformanceConfigLatencyOrStr | None](
                    "X-Amzn-Bedrock-PerformanceConfig-Latency", x_amzn_bedrock_performance_config_latency
                ),
                param[XAmznBedrockServiceTierOrStr | None]("X-Amzn-Bedrock-Service-Tier", x_amzn_bedrock_service_tier),
                param[str | None]("X-Amzn-Bedrock-Request-Metadata", x_amzn_bedrock_request_metadata),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InvokeModelResponse],
            error_mapper=invoke_model_error_mapper,
            request_options=request_options,
        )

    def invoke_model_with_response_stream(
        self,
        model_id: str,
        *,
        x_amzn_bedrock_accept: str | None = None,
        x_amzn_bedrock_trace: XAmznBedrockTraceOrStr | None = None,
        x_amzn_bedrock_guardrail_identifier: str | None = None,
        x_amzn_bedrock_guardrail_version: str | None = None,
        x_amzn_bedrock_performance_config_latency: XAmznBedrockPerformanceConfigLatencyOrStr | None = None,
        x_amzn_bedrock_service_tier: XAmznBedrockServiceTierOrStr | None = None,
        x_amzn_bedrock_request_metadata: str | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeModelWithResponseStreamResponse, InvokeModelWithResponseStreamErrorBody]:
        """Invoke the specified Amazon Bedrock model to run inference using the prompt and inference parameters provided
        in the request body. The response is returned in a stream. To see if a model supports streaming, call
        GetFoundationModel and check the responseStreamingSupported field in the response. The CLI doesn't support
        streaming operations in Amazon Bedrock, including InvokeModelWithResponseStream. For example code, see Invoke
        model with streaming code example in the Amazon Bedrock User Guide. This operation requires permissions to
        perform the bedrock:InvokeModelWithResponseStream action. To deny all inference access to resources that you
        specify in the modelId field, you need to deny access to the bedrock:InvokeModel and
        bedrock:InvokeModelWithResponseStream actions. Doing this also denies access to the resource through the
        Converse API actions (Converse and ConverseStream). For more information see Deny access for inference on
        specific models. For troubleshooting some of the common errors you might encounter when using the
        InvokeModelWithResponseStream API, see Troubleshooting Amazon Bedrock API Error Codes in the Amazon Bedrock User
        Guide

        Args:
            model_id: The unique identifier of the model to invoke to run inference. The modelId to provide depends on
                the type of model or throughput that you use: If you use a base model, specify the model ID or its ARN.
                For a list of model IDs for base models, see Amazon Bedrock base model IDs (on-demand throughput) in the
                Amazon Bedrock User Guide. If you use an inference profile, specify the inference profile ID or its ARN.
                For a list of inference profile IDs, see Supported Regions and models for cross-region inference in the
                Amazon Bedrock User Guide. If you use a provisioned model, specify the ARN of the Pro
            x_amzn_bedrock_accept: The desired MIME type of the inference body in the response. The default value is
                application/json.
            x_amzn_bedrock_trace: Specifies whether to enable or disable the Bedrock trace. If enabled, you can see the
                full Bedrock trace.
            x_amzn_bedrock_guardrail_identifier: The unique identifier of the guardrail that you want to use. If you
                don't provide a value, no guardrail is applied to the invocation. An error is thrown in the following
                situations. You don't provide a guardrail identifier but you specify the amazon-bedrock-guardrailConfig
                field in the request body. You enable the guardrail but the contentType isn't application/json. You
                provide a guardrail identifier, but guardrailVersion isn't specified.
            x_amzn_bedrock_guardrail_version: The version number for the guardrail. The value can also be DRAFT.
            x_amzn_bedrock_performance_config_latency: Model performance settings for the request.
            x_amzn_bedrock_service_tier: Specifies the processing tier type used for serving the request.
            x_amzn_bedrock_request_metadata: Key-value pairs that you can use to filter invocation logs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api(
                "/model/{modelId}/invoke-with-response-stream"
            ),
            path_params=[param[str]("modelId", model_id)],
            headers=[
                param[str | None]("X-Amzn-Bedrock-Accept", x_amzn_bedrock_accept),
                param[XAmznBedrockTraceOrStr | None]("X-Amzn-Bedrock-Trace", x_amzn_bedrock_trace),
                param[str | None]("X-Amzn-Bedrock-GuardrailIdentifier", x_amzn_bedrock_guardrail_identifier),
                param[str | None]("X-Amzn-Bedrock-GuardrailVersion", x_amzn_bedrock_guardrail_version),
                param[XAmznBedrockPerformanceConfigLatencyOrStr | None](
                    "X-Amzn-Bedrock-PerformanceConfig-Latency", x_amzn_bedrock_performance_config_latency
                ),
                param[XAmznBedrockServiceTierOrStr | None]("X-Amzn-Bedrock-Service-Tier", x_amzn_bedrock_service_tier),
                param[str | None]("X-Amzn-Bedrock-Request-Metadata", x_amzn_bedrock_request_metadata),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InvokeModelWithResponseStreamResponse],
            error_mapper=invoke_model_with_response_stream_error_mapper,
            request_options=request_options,
        )


class AsyncInferenceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def invoke_model(
        self,
        model_id: str,
        *,
        accept: str | None = None,
        x_amzn_bedrock_trace: XAmznBedrockTraceOrStr | None = None,
        x_amzn_bedrock_guardrail_identifier: str | None = None,
        x_amzn_bedrock_guardrail_version: str | None = None,
        x_amzn_bedrock_performance_config_latency: XAmznBedrockPerformanceConfigLatencyOrStr | None = None,
        x_amzn_bedrock_service_tier: XAmznBedrockServiceTierOrStr | None = None,
        x_amzn_bedrock_request_metadata: str | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeModelResponse, InvokeModelErrorBody]:
        """Invokes the specified Amazon Bedrock model to run inference using the prompt and inference parameters
        provided in the request body. You use model inference to generate text, images, and embeddings. For example
        code, see Invoke model code examples in the Amazon Bedrock User Guide. This operation requires permission for
        the bedrock:InvokeModel action. To deny all inference access to resources that you specify in the modelId field,
        you need to deny access to the bedrock:InvokeModel and bedrock:InvokeModelWithResponseStream actions. Doing this
        also denies access to the resource through the Converse API actions (Converse and ConverseStream). For more
        information see Deny access for inference on specific models. For troubleshooting some of the common errors you
        might encounter when using the InvokeModel API, see Troubleshooting Amazon Bedrock API Error Codes in the Amazon
        Bedrock User Guide

        Args:
            model_id: The unique identifier of the model to invoke to run inference. The modelId to provide depends on
                the type of model or throughput that you use: If you use a base model, specify the model ID or its ARN.
                For a list of model IDs for base models, see Amazon Bedrock base model IDs (on-demand throughput) in the
                Amazon Bedrock User Guide. If you use an inference profile, specify the inference profile ID or its ARN.
                For a list of inference profile IDs, see Supported Regions and models for cross-region inference in the
                Amazon Bedrock User Guide. If you use a provisioned model, specify the ARN of the Pro
            accept: The desired MIME type of the inference body in the response. The default value is application/json.
            x_amzn_bedrock_trace: Specifies whether to enable or disable the Bedrock trace. If enabled, you can see the
                full Bedrock trace.
            x_amzn_bedrock_guardrail_identifier: The unique identifier of the guardrail that you want to use. If you
                don't provide a value, no guardrail is applied to the invocation. An error will be thrown in the
                following situations. You don't provide a guardrail identifier but you specify the
                amazon-bedrock-guardrailConfig field in the request body. You enable the guardrail but the contentType
                isn't application/json. You provide a guardrail identifier, but guardrailVersion isn't specified.
            x_amzn_bedrock_guardrail_version: The version number for the guardrail. The value can also be DRAFT.
            x_amzn_bedrock_performance_config_latency: Model performance settings for the request.
            x_amzn_bedrock_service_tier: Specifies the processing tier type used for serving the request.
            x_amzn_bedrock_request_metadata: Key-value pairs that you can use to filter invocation logs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api("/model/{modelId}/invoke"),
            path_params=[param[str]("modelId", model_id)],
            headers=[
                param[str | None]("Accept", accept),
                param[XAmznBedrockTraceOrStr | None]("X-Amzn-Bedrock-Trace", x_amzn_bedrock_trace),
                param[str | None]("X-Amzn-Bedrock-GuardrailIdentifier", x_amzn_bedrock_guardrail_identifier),
                param[str | None]("X-Amzn-Bedrock-GuardrailVersion", x_amzn_bedrock_guardrail_version),
                param[XAmznBedrockPerformanceConfigLatencyOrStr | None](
                    "X-Amzn-Bedrock-PerformanceConfig-Latency", x_amzn_bedrock_performance_config_latency
                ),
                param[XAmznBedrockServiceTierOrStr | None]("X-Amzn-Bedrock-Service-Tier", x_amzn_bedrock_service_tier),
                param[str | None]("X-Amzn-Bedrock-Request-Metadata", x_amzn_bedrock_request_metadata),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InvokeModelResponse],
            error_mapper=invoke_model_error_mapper,
            request_options=request_options,
        )

    async def invoke_model_with_response_stream(
        self,
        model_id: str,
        *,
        x_amzn_bedrock_accept: str | None = None,
        x_amzn_bedrock_trace: XAmznBedrockTraceOrStr | None = None,
        x_amzn_bedrock_guardrail_identifier: str | None = None,
        x_amzn_bedrock_guardrail_version: str | None = None,
        x_amzn_bedrock_performance_config_latency: XAmznBedrockPerformanceConfigLatencyOrStr | None = None,
        x_amzn_bedrock_service_tier: XAmznBedrockServiceTierOrStr | None = None,
        x_amzn_bedrock_request_metadata: str | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeModelWithResponseStreamResponse, InvokeModelWithResponseStreamErrorBody]:
        """Invoke the specified Amazon Bedrock model to run inference using the prompt and inference parameters provided
        in the request body. The response is returned in a stream. To see if a model supports streaming, call
        GetFoundationModel and check the responseStreamingSupported field in the response. The CLI doesn't support
        streaming operations in Amazon Bedrock, including InvokeModelWithResponseStream. For example code, see Invoke
        model with streaming code example in the Amazon Bedrock User Guide. This operation requires permissions to
        perform the bedrock:InvokeModelWithResponseStream action. To deny all inference access to resources that you
        specify in the modelId field, you need to deny access to the bedrock:InvokeModel and
        bedrock:InvokeModelWithResponseStream actions. Doing this also denies access to the resource through the
        Converse API actions (Converse and ConverseStream). For more information see Deny access for inference on
        specific models. For troubleshooting some of the common errors you might encounter when using the
        InvokeModelWithResponseStream API, see Troubleshooting Amazon Bedrock API Error Codes in the Amazon Bedrock User
        Guide

        Args:
            model_id: The unique identifier of the model to invoke to run inference. The modelId to provide depends on
                the type of model or throughput that you use: If you use a base model, specify the model ID or its ARN.
                For a list of model IDs for base models, see Amazon Bedrock base model IDs (on-demand throughput) in the
                Amazon Bedrock User Guide. If you use an inference profile, specify the inference profile ID or its ARN.
                For a list of inference profile IDs, see Supported Regions and models for cross-region inference in the
                Amazon Bedrock User Guide. If you use a provisioned model, specify the ARN of the Pro
            x_amzn_bedrock_accept: The desired MIME type of the inference body in the response. The default value is
                application/json.
            x_amzn_bedrock_trace: Specifies whether to enable or disable the Bedrock trace. If enabled, you can see the
                full Bedrock trace.
            x_amzn_bedrock_guardrail_identifier: The unique identifier of the guardrail that you want to use. If you
                don't provide a value, no guardrail is applied to the invocation. An error is thrown in the following
                situations. You don't provide a guardrail identifier but you specify the amazon-bedrock-guardrailConfig
                field in the request body. You enable the guardrail but the contentType isn't application/json. You
                provide a guardrail identifier, but guardrailVersion isn't specified.
            x_amzn_bedrock_guardrail_version: The version number for the guardrail. The value can also be DRAFT.
            x_amzn_bedrock_performance_config_latency: Model performance settings for the request.
            x_amzn_bedrock_service_tier: Specifies the processing tier type used for serving the request.
            x_amzn_bedrock_request_metadata: Key-value pairs that you can use to filter invocation logs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api(
                "/model/{modelId}/invoke-with-response-stream"
            ),
            path_params=[param[str]("modelId", model_id)],
            headers=[
                param[str | None]("X-Amzn-Bedrock-Accept", x_amzn_bedrock_accept),
                param[XAmznBedrockTraceOrStr | None]("X-Amzn-Bedrock-Trace", x_amzn_bedrock_trace),
                param[str | None]("X-Amzn-Bedrock-GuardrailIdentifier", x_amzn_bedrock_guardrail_identifier),
                param[str | None]("X-Amzn-Bedrock-GuardrailVersion", x_amzn_bedrock_guardrail_version),
                param[XAmznBedrockPerformanceConfigLatencyOrStr | None](
                    "X-Amzn-Bedrock-PerformanceConfig-Latency", x_amzn_bedrock_performance_config_latency
                ),
                param[XAmznBedrockServiceTierOrStr | None]("X-Amzn-Bedrock-Service-Tier", x_amzn_bedrock_service_tier),
                param[str | None]("X-Amzn-Bedrock-Request-Metadata", x_amzn_bedrock_request_metadata),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InvokeModelWithResponseStreamResponse],
            error_mapper=invoke_model_with_response_stream_error_mapper,
            request_options=request_options,
        )
