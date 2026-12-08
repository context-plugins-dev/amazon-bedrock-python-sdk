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
from ..errors.create_automated_reasoning_policy_test_case_error import (
    CreateAutomatedReasoningPolicyTestCaseErrorBody,
    create_automated_reasoning_policy_test_case_error_mapper,
)
from ..errors.delete_automated_reasoning_policy_test_case_error import (
    DeleteAutomatedReasoningPolicyTestCaseErrorBody,
    delete_automated_reasoning_policy_test_case_error_mapper,
)
from ..errors.get_automated_reasoning_policy_test_case_error import (
    GetAutomatedReasoningPolicyTestCaseErrorBody,
    get_automated_reasoning_policy_test_case_error_mapper,
)
from ..errors.list_automated_reasoning_policy_test_cases_error import (
    ListAutomatedReasoningPolicyTestCasesErrorBody,
    list_automated_reasoning_policy_test_cases_error_mapper,
)
from ..errors.update_automated_reasoning_policy_test_case_error import (
    UpdateAutomatedReasoningPolicyTestCaseErrorBody,
    update_automated_reasoning_policy_test_case_error_mapper,
)
from ..models.automated_reasoning_policies_test_cases_request import (
    AutomatedReasoningPoliciesTestCasesRequest,
    AutomatedReasoningPoliciesTestCasesRequestDict,
)
from ..models.automated_reasoning_policies_test_cases_request_update_automated_reasoning_policy_test_case import (
    AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCase,
    AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCaseDict,
)
from ..models.create_automated_reasoning_policy_test_case_response import CreateAutomatedReasoningPolicyTestCaseResponse
from ..models.get_automated_reasoning_policy_test_case_response import GetAutomatedReasoningPolicyTestCaseResponse
from ..models.list_automated_reasoning_policy_test_cases_response import ListAutomatedReasoningPolicyTestCasesResponse
from ..models.update_automated_reasoning_policy_test_case_response import UpdateAutomatedReasoningPolicyTestCaseResponse
from ..server.server import Server


class TestCases:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TestCasesWithRawResponse(client, server, auth)

    def create_automated_reasoning_policy_test_case(
        self,
        policy_arn: str,
        *,
        body: AutomatedReasoningPoliciesTestCasesRequest | AutomatedReasoningPoliciesTestCasesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAutomatedReasoningPolicyTestCaseResponse:
        """Creates a test for an Automated Reasoning policy. Tests validate that your policy works as expected by
        providing sample inputs and expected outcomes. Use tests to verify policy behavior before deploying to
        production.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to create the test.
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
            self._with_raw_response.create_automated_reasoning_policy_test_case(
                policy_arn, body=body, request_options=request_options
            ),
        )

    def delete_automated_reasoning_policy_test_case(
        self,
        policy_arn: str,
        test_case_id: str,
        updated_at: RFC3339DateTime,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an Automated Reasoning policy test. This operation is idempotent; if you delete a test more than
        once, each call succeeds.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy that contains the test.
            test_case_id: The unique identifier of the test to delete.
            updated_at: The timestamp when the test was last updated. This is used as a concurrency token to prevent
                conflicting modifications.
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
            self._with_raw_response.delete_automated_reasoning_policy_test_case(
                policy_arn, test_case_id, updated_at, request_options=request_options
            ),
        )

    def get_automated_reasoning_policy_test_case(
        self, policy_arn: str, test_case_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAutomatedReasoningPolicyTestCaseResponse:
        """Retrieves details about a specific Automated Reasoning policy test.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy that contains the test.
            test_case_id: The unique identifier of the test to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_automated_reasoning_policy_test_case(
                policy_arn, test_case_id, request_options=request_options
            ),
        )

    def list_automated_reasoning_policy_test_cases(
        self,
        policy_arn: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAutomatedReasoningPolicyTestCasesResponse:
        """Lists tests for an Automated Reasoning policy. We recommend using pagination to ensure that the operation
        returns quickly and successfully.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to list tests.
            next_token: The pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of tests to return in a single call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_automated_reasoning_policy_test_cases(
                policy_arn, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_automated_reasoning_policy_test_case(
        self,
        policy_arn: str,
        test_case_id: str,
        *,
        body: (
            AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCase
            | AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCaseDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAutomatedReasoningPolicyTestCaseResponse:
        """Updates an existing Automated Reasoning policy test. You can modify the content, query, expected result, and
        confidence threshold.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy that contains the test.
            test_case_id: The unique identifier of the test to update.
            body: The request body.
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
            self._with_raw_response.update_automated_reasoning_policy_test_case(
                policy_arn, test_case_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TestCasesWithRawResponse:
        return self._with_raw_response


class AsyncTestCases:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTestCasesWithRawResponse(client, server, auth)

    async def create_automated_reasoning_policy_test_case(
        self,
        policy_arn: str,
        *,
        body: AutomatedReasoningPoliciesTestCasesRequest | AutomatedReasoningPoliciesTestCasesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAutomatedReasoningPolicyTestCaseResponse:
        """Creates a test for an Automated Reasoning policy. Tests validate that your policy works as expected by
        providing sample inputs and expected outcomes. Use tests to verify policy behavior before deploying to
        production.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to create the test.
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
            await self._with_raw_response.create_automated_reasoning_policy_test_case(
                policy_arn, body=body, request_options=request_options
            ),
        )

    async def delete_automated_reasoning_policy_test_case(
        self,
        policy_arn: str,
        test_case_id: str,
        updated_at: RFC3339DateTime,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an Automated Reasoning policy test. This operation is idempotent; if you delete a test more than
        once, each call succeeds.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy that contains the test.
            test_case_id: The unique identifier of the test to delete.
            updated_at: The timestamp when the test was last updated. This is used as a concurrency token to prevent
                conflicting modifications.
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
            await self._with_raw_response.delete_automated_reasoning_policy_test_case(
                policy_arn, test_case_id, updated_at, request_options=request_options
            ),
        )

    async def get_automated_reasoning_policy_test_case(
        self, policy_arn: str, test_case_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAutomatedReasoningPolicyTestCaseResponse:
        """Retrieves details about a specific Automated Reasoning policy test.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy that contains the test.
            test_case_id: The unique identifier of the test to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_automated_reasoning_policy_test_case(
                policy_arn, test_case_id, request_options=request_options
            ),
        )

    async def list_automated_reasoning_policy_test_cases(
        self,
        policy_arn: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAutomatedReasoningPolicyTestCasesResponse:
        """Lists tests for an Automated Reasoning policy. We recommend using pagination to ensure that the operation
        returns quickly and successfully.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to list tests.
            next_token: The pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of tests to return in a single call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_automated_reasoning_policy_test_cases(
                policy_arn, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_automated_reasoning_policy_test_case(
        self,
        policy_arn: str,
        test_case_id: str,
        *,
        body: (
            AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCase
            | AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCaseDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAutomatedReasoningPolicyTestCaseResponse:
        """Updates an existing Automated Reasoning policy test. You can modify the content, query, expected result, and
        confidence threshold.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy that contains the test.
            test_case_id: The unique identifier of the test to update.
            body: The request body.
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
            await self._with_raw_response.update_automated_reasoning_policy_test_case(
                policy_arn, test_case_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTestCasesWithRawResponse:
        return self._with_raw_response


class TestCasesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_automated_reasoning_policy_test_case(
        self,
        policy_arn: str,
        *,
        body: AutomatedReasoningPoliciesTestCasesRequest | AutomatedReasoningPoliciesTestCasesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAutomatedReasoningPolicyTestCaseResponse, CreateAutomatedReasoningPolicyTestCaseErrorBody]:
        """Creates a test for an Automated Reasoning policy. Tests validate that your policy works as expected by
        providing sample inputs and expected outcomes. Use tests to verify policy behavior before deploying to
        production.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to create the test.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/test-cases"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AutomatedReasoningPoliciesTestCasesRequest | AutomatedReasoningPoliciesTestCasesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAutomatedReasoningPolicyTestCaseResponse],
            error_mapper=create_automated_reasoning_policy_test_case_error_mapper,
            request_options=request_options,
        )

    def delete_automated_reasoning_policy_test_case(
        self,
        policy_arn: str,
        test_case_id: str,
        updated_at: RFC3339DateTime,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteAutomatedReasoningPolicyTestCaseErrorBody]:
        """Deletes an Automated Reasoning policy test. This operation is idempotent; if you delete a test more than
        once, each call succeeds.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy that contains the test.
            test_case_id: The unique identifier of the test to delete.
            updated_at: The timestamp when the test was last updated. This is used as a concurrency token to prevent
                conflicting modifications.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/test-cases/{testCaseId}"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("testCaseId", test_case_id)],
            query_params=[param[RFC3339DateTime]("updatedAt", updated_at)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_automated_reasoning_policy_test_case_error_mapper,
            request_options=request_options,
        )

    def get_automated_reasoning_policy_test_case(
        self, policy_arn: str, test_case_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAutomatedReasoningPolicyTestCaseResponse, GetAutomatedReasoningPolicyTestCaseErrorBody]:
        """Retrieves details about a specific Automated Reasoning policy test.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy that contains the test.
            test_case_id: The unique identifier of the test to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/test-cases/{testCaseId}"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("testCaseId", test_case_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAutomatedReasoningPolicyTestCaseResponse],
            error_mapper=get_automated_reasoning_policy_test_case_error_mapper,
            request_options=request_options,
        )

    def list_automated_reasoning_policy_test_cases(
        self,
        policy_arn: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAutomatedReasoningPolicyTestCasesResponse, ListAutomatedReasoningPolicyTestCasesErrorBody]:
        """Lists tests for an Automated Reasoning policy. We recommend using pagination to ensure that the operation
        returns quickly and successfully.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to list tests.
            next_token: The pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of tests to return in a single call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/test-cases"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAutomatedReasoningPolicyTestCasesResponse],
            error_mapper=list_automated_reasoning_policy_test_cases_error_mapper,
            request_options=request_options,
        )

    def update_automated_reasoning_policy_test_case(
        self,
        policy_arn: str,
        test_case_id: str,
        *,
        body: (
            AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCase
            | AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCaseDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAutomatedReasoningPolicyTestCaseResponse, UpdateAutomatedReasoningPolicyTestCaseErrorBody]:
        """Updates an existing Automated Reasoning policy test. You can modify the content, query, expected result, and
        confidence threshold.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy that contains the test.
            test_case_id: The unique identifier of the test to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/test-cases/{testCaseId}"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("testCaseId", test_case_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCase
                    | AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCaseDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAutomatedReasoningPolicyTestCaseResponse],
            error_mapper=update_automated_reasoning_policy_test_case_error_mapper,
            request_options=request_options,
        )


class AsyncTestCasesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_automated_reasoning_policy_test_case(
        self,
        policy_arn: str,
        *,
        body: AutomatedReasoningPoliciesTestCasesRequest | AutomatedReasoningPoliciesTestCasesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAutomatedReasoningPolicyTestCaseResponse, CreateAutomatedReasoningPolicyTestCaseErrorBody]:
        """Creates a test for an Automated Reasoning policy. Tests validate that your policy works as expected by
        providing sample inputs and expected outcomes. Use tests to verify policy behavior before deploying to
        production.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to create the test.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/test-cases"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AutomatedReasoningPoliciesTestCasesRequest | AutomatedReasoningPoliciesTestCasesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAutomatedReasoningPolicyTestCaseResponse],
            error_mapper=create_automated_reasoning_policy_test_case_error_mapper,
            request_options=request_options,
        )

    async def delete_automated_reasoning_policy_test_case(
        self,
        policy_arn: str,
        test_case_id: str,
        updated_at: RFC3339DateTime,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteAutomatedReasoningPolicyTestCaseErrorBody]:
        """Deletes an Automated Reasoning policy test. This operation is idempotent; if you delete a test more than
        once, each call succeeds.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy that contains the test.
            test_case_id: The unique identifier of the test to delete.
            updated_at: The timestamp when the test was last updated. This is used as a concurrency token to prevent
                conflicting modifications.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/test-cases/{testCaseId}"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("testCaseId", test_case_id)],
            query_params=[param[RFC3339DateTime]("updatedAt", updated_at)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_automated_reasoning_policy_test_case_error_mapper,
            request_options=request_options,
        )

    async def get_automated_reasoning_policy_test_case(
        self, policy_arn: str, test_case_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAutomatedReasoningPolicyTestCaseResponse, GetAutomatedReasoningPolicyTestCaseErrorBody]:
        """Retrieves details about a specific Automated Reasoning policy test.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy that contains the test.
            test_case_id: The unique identifier of the test to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/test-cases/{testCaseId}"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("testCaseId", test_case_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAutomatedReasoningPolicyTestCaseResponse],
            error_mapper=get_automated_reasoning_policy_test_case_error_mapper,
            request_options=request_options,
        )

    async def list_automated_reasoning_policy_test_cases(
        self,
        policy_arn: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAutomatedReasoningPolicyTestCasesResponse, ListAutomatedReasoningPolicyTestCasesErrorBody]:
        """Lists tests for an Automated Reasoning policy. We recommend using pagination to ensure that the operation
        returns quickly and successfully.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to list tests.
            next_token: The pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of tests to return in a single call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/test-cases"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAutomatedReasoningPolicyTestCasesResponse],
            error_mapper=list_automated_reasoning_policy_test_cases_error_mapper,
            request_options=request_options,
        )

    async def update_automated_reasoning_policy_test_case(
        self,
        policy_arn: str,
        test_case_id: str,
        *,
        body: (
            AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCase
            | AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCaseDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAutomatedReasoningPolicyTestCaseResponse, UpdateAutomatedReasoningPolicyTestCaseErrorBody]:
        """Updates an existing Automated Reasoning policy test. You can modify the content, query, expected result, and
        confidence threshold.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy that contains the test.
            test_case_id: The unique identifier of the test to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/test-cases/{testCaseId}"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("testCaseId", test_case_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCase
                    | AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCaseDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAutomatedReasoningPolicyTestCaseResponse],
            error_mapper=update_automated_reasoning_policy_test_case_error_mapper,
            request_options=request_options,
        )
