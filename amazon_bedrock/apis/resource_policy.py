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
from ..errors.delete_resource_policy_amazon_bedrock_resource_policy_api_error import (
    DeleteResourcePolicyAmazonBedrockResourcePolicyApiErrorBody,
    delete_resource_policy_amazon_bedrock_resource_policy_api_error_mapper,
)
from ..errors.delete_resource_policy_error import DeleteResourcePolicyErrorBody, delete_resource_policy_error_mapper
from ..errors.get_resource_policy1_error import GetResourcePolicy1ErrorBody, get_resource_policy1_error_mapper
from ..errors.get_resource_policy_error import GetResourcePolicyErrorBody, get_resource_policy_error_mapper
from ..errors.put_resource_policy_amazon_bedrock_resource_policy_api_error import (
    PutResourcePolicyAmazonBedrockResourcePolicyApiErrorBody,
    put_resource_policy_amazon_bedrock_resource_policy_api_error_mapper,
)
from ..errors.put_resource_policy_error import PutResourcePolicyErrorBody, put_resource_policy_error_mapper
from ..models.bedrock_agent_delete_resource_policy_response import BedrockAgentDeleteResourcePolicyResponse
from ..models.bedrock_agent_get_resource_policy_response import BedrockAgentGetResourcePolicyResponse
from ..models.bedrock_agent_put_resource_policy_response import BedrockAgentPutResourcePolicyResponse
from ..models.get_resource_policy_response import GetResourcePolicyResponse
from ..models.put_resource_policy_response import PutResourcePolicyResponse
from ..models.resource_policy_request import ResourcePolicyRequest, ResourcePolicyRequestDict
from ..models.resourcepolicy_request_put_resource_policy import (
    ResourcepolicyRequestPutResourcePolicy,
    ResourcepolicyRequestPutResourcePolicyDict,
)
from ..server.server import Server


class ResourcePolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ResourcePolicyWithRawResponse(client, server, auth)

    def delete_resource_policy(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a previously created Bedrock resource policy.

        Args:
            resource_arn: The ARN of the Bedrock resource to which this resource policy applies.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_resource_policy(resource_arn, request_options=request_options))

    def delete_resource_policy_amazon_bedrock_resource_policy_api(
        self,
        resource_arn: str,
        *,
        expected_revision_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BedrockAgentDeleteResourcePolicyResponse:
        """Removes the resource policy associated with a knowledge base. After deletion, other AWS accounts can no
        longer access the knowledge base using cross-account permissions.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the knowledge base to remove the resource policy from.
            expected_revision_id: The expected revision identifier of the resource policy. Use this to prevent conflicts
                when multiple users update the same policy concurrently.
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
            self._with_raw_response.delete_resource_policy_amazon_bedrock_resource_policy_api(
                resource_arn, expected_revision_id=expected_revision_id, request_options=request_options
            ),
        )

    def get_resource_policy(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetResourcePolicyResponse:
        """Gets the resource policy document for a Bedrock resource

        Args:
            resource_arn: The ARN of the Bedrock resource to which this resource policy applies.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_resource_policy(resource_arn, request_options=request_options))

    def get_resource_policy1(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> BedrockAgentGetResourcePolicyResponse:
        """Retrieves the resource policy associated with a knowledge base.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the knowledge base to retrieve the resource policy for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_resource_policy1(resource_arn, request_options=request_options))

    def put_resource_policy(
        self,
        *,
        body: ResourcePolicyRequest | ResourcePolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutResourcePolicyResponse:
        """Adds a resource policy for a Bedrock resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ThrottlingException ``error`` is ``ConflictException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.put_resource_policy(body=body, request_options=request_options))

    def put_resource_policy_amazon_bedrock_resource_policy_api(
        self,
        resource_arn: str,
        *,
        body: ResourcepolicyRequestPutResourcePolicy | ResourcepolicyRequestPutResourcePolicyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BedrockAgentPutResourcePolicyResponse:
        """Associates a resource policy with a knowledge base. A resource policy allows other AWS accounts to access the
        knowledge base. For more information, see Cross-account access for knowledge bases.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the knowledge base to attach the resource policy to.
            body: The request body.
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
            self._with_raw_response.put_resource_policy_amazon_bedrock_resource_policy_api(
                resource_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ResourcePolicyWithRawResponse:
        return self._with_raw_response


class AsyncResourcePolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncResourcePolicyWithRawResponse(client, server, auth)

    async def delete_resource_policy(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a previously created Bedrock resource policy.

        Args:
            resource_arn: The ARN of the Bedrock resource to which this resource policy applies.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_resource_policy(resource_arn, request_options=request_options)
        )

    async def delete_resource_policy_amazon_bedrock_resource_policy_api(
        self,
        resource_arn: str,
        *,
        expected_revision_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BedrockAgentDeleteResourcePolicyResponse:
        """Removes the resource policy associated with a knowledge base. After deletion, other AWS accounts can no
        longer access the knowledge base using cross-account permissions.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the knowledge base to remove the resource policy from.
            expected_revision_id: The expected revision identifier of the resource policy. Use this to prevent conflicts
                when multiple users update the same policy concurrently.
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
            await self._with_raw_response.delete_resource_policy_amazon_bedrock_resource_policy_api(
                resource_arn, expected_revision_id=expected_revision_id, request_options=request_options
            ),
        )

    async def get_resource_policy(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetResourcePolicyResponse:
        """Gets the resource policy document for a Bedrock resource

        Args:
            resource_arn: The ARN of the Bedrock resource to which this resource policy applies.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_resource_policy(resource_arn, request_options=request_options))

    async def get_resource_policy1(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> BedrockAgentGetResourcePolicyResponse:
        """Retrieves the resource policy associated with a knowledge base.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the knowledge base to retrieve the resource policy for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_resource_policy1(resource_arn, request_options=request_options))

    async def put_resource_policy(
        self,
        *,
        body: ResourcePolicyRequest | ResourcePolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutResourcePolicyResponse:
        """Adds a resource policy for a Bedrock resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ThrottlingException ``error`` is ``ConflictException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.put_resource_policy(body=body, request_options=request_options))

    async def put_resource_policy_amazon_bedrock_resource_policy_api(
        self,
        resource_arn: str,
        *,
        body: ResourcepolicyRequestPutResourcePolicy | ResourcepolicyRequestPutResourcePolicyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BedrockAgentPutResourcePolicyResponse:
        """Associates a resource policy with a knowledge base. A resource policy allows other AWS accounts to access the
        knowledge base. For more information, see Cross-account access for knowledge bases.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the knowledge base to attach the resource policy to.
            body: The request body.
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
            await self._with_raw_response.put_resource_policy_amazon_bedrock_resource_policy_api(
                resource_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncResourcePolicyWithRawResponse:
        return self._with_raw_response


class ResourcePolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_resource_policy(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteResourcePolicyErrorBody]:
        """Deletes a previously created Bedrock resource policy.

        Args:
            resource_arn: The ARN of the Bedrock resource to which this resource policy applies.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/resource-policy/{resourceArn}"
            ),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_resource_policy_error_mapper,
            request_options=request_options,
        )

    def delete_resource_policy_amazon_bedrock_resource_policy_api(
        self,
        resource_arn: str,
        *,
        expected_revision_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        BedrockAgentDeleteResourcePolicyResponse, DeleteResourcePolicyAmazonBedrockResourcePolicyApiErrorBody
    ]:
        """Removes the resource policy associated with a knowledge base. After deletion, other AWS accounts can no
        longer access the knowledge base using cross-account permissions.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the knowledge base to remove the resource policy from.
            expected_revision_id: The expected revision identifier of the resource policy. Use this to prevent conflicts
                when multiple users update the same policy concurrently.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/resourcepolicy/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[str | None]("expectedRevisionId", expected_revision_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BedrockAgentDeleteResourcePolicyResponse],
            error_mapper=delete_resource_policy_amazon_bedrock_resource_policy_api_error_mapper,
            request_options=request_options,
        )

    def get_resource_policy(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetResourcePolicyResponse, GetResourcePolicyErrorBody]:
        """Gets the resource policy document for a Bedrock resource

        Args:
            resource_arn: The ARN of the Bedrock resource to which this resource policy applies.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/resource-policy/{resourceArn}"
            ),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetResourcePolicyResponse],
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    def get_resource_policy1(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[BedrockAgentGetResourcePolicyResponse, GetResourcePolicy1ErrorBody]:
        """Retrieves the resource policy associated with a knowledge base.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the knowledge base to retrieve the resource policy for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/resourcepolicy/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BedrockAgentGetResourcePolicyResponse],
            error_mapper=get_resource_policy1_error_mapper,
            request_options=request_options,
        )

    def put_resource_policy(
        self,
        *,
        body: ResourcePolicyRequest | ResourcePolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutResourcePolicyResponse, PutResourcePolicyErrorBody]:
        """Adds a resource policy for a Bedrock resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/resource-policy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourcePolicyRequest | ResourcePolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutResourcePolicyResponse],
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )

    def put_resource_policy_amazon_bedrock_resource_policy_api(
        self,
        resource_arn: str,
        *,
        body: ResourcepolicyRequestPutResourcePolicy | ResourcepolicyRequestPutResourcePolicyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BedrockAgentPutResourcePolicyResponse, PutResourcePolicyAmazonBedrockResourcePolicyApiErrorBody]:
        """Associates a resource policy with a knowledge base. A resource policy allows other AWS accounts to access the
        knowledge base. For more information, see Cross-account access for knowledge bases.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the knowledge base to attach the resource policy to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/resourcepolicy/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourcepolicyRequestPutResourcePolicy | ResourcepolicyRequestPutResourcePolicyDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BedrockAgentPutResourcePolicyResponse],
            error_mapper=put_resource_policy_amazon_bedrock_resource_policy_api_error_mapper,
            request_options=request_options,
        )


class AsyncResourcePolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_resource_policy(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteResourcePolicyErrorBody]:
        """Deletes a previously created Bedrock resource policy.

        Args:
            resource_arn: The ARN of the Bedrock resource to which this resource policy applies.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/resource-policy/{resourceArn}"
            ),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def delete_resource_policy_amazon_bedrock_resource_policy_api(
        self,
        resource_arn: str,
        *,
        expected_revision_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        BedrockAgentDeleteResourcePolicyResponse, DeleteResourcePolicyAmazonBedrockResourcePolicyApiErrorBody
    ]:
        """Removes the resource policy associated with a knowledge base. After deletion, other AWS accounts can no
        longer access the knowledge base using cross-account permissions.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the knowledge base to remove the resource policy from.
            expected_revision_id: The expected revision identifier of the resource policy. Use this to prevent conflicts
                when multiple users update the same policy concurrently.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/resourcepolicy/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[str | None]("expectedRevisionId", expected_revision_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BedrockAgentDeleteResourcePolicyResponse],
            error_mapper=delete_resource_policy_amazon_bedrock_resource_policy_api_error_mapper,
            request_options=request_options,
        )

    async def get_resource_policy(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetResourcePolicyResponse, GetResourcePolicyErrorBody]:
        """Gets the resource policy document for a Bedrock resource

        Args:
            resource_arn: The ARN of the Bedrock resource to which this resource policy applies.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/resource-policy/{resourceArn}"
            ),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetResourcePolicyResponse],
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def get_resource_policy1(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[BedrockAgentGetResourcePolicyResponse, GetResourcePolicy1ErrorBody]:
        """Retrieves the resource policy associated with a knowledge base.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the knowledge base to retrieve the resource policy for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/resourcepolicy/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BedrockAgentGetResourcePolicyResponse],
            error_mapper=get_resource_policy1_error_mapper,
            request_options=request_options,
        )

    async def put_resource_policy(
        self,
        *,
        body: ResourcePolicyRequest | ResourcePolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutResourcePolicyResponse, PutResourcePolicyErrorBody]:
        """Adds a resource policy for a Bedrock resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/resource-policy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourcePolicyRequest | ResourcePolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutResourcePolicyResponse],
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def put_resource_policy_amazon_bedrock_resource_policy_api(
        self,
        resource_arn: str,
        *,
        body: ResourcepolicyRequestPutResourcePolicy | ResourcepolicyRequestPutResourcePolicyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BedrockAgentPutResourcePolicyResponse, PutResourcePolicyAmazonBedrockResourcePolicyApiErrorBody]:
        """Associates a resource policy with a knowledge base. A resource policy allows other AWS accounts to access the
        knowledge base. For more information, see Cross-account access for knowledge bases.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the knowledge base to attach the resource policy to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/resourcepolicy/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourcepolicyRequestPutResourcePolicy | ResourcepolicyRequestPutResourcePolicyDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BedrockAgentPutResourcePolicyResponse],
            error_mapper=put_resource_policy_amazon_bedrock_resource_policy_api_error_mapper,
            request_options=request_options,
        )
