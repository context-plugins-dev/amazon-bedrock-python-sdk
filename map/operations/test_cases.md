<!-- Generated file — do not edit; regenerated with the SDK. -->

# TestCases — operations

Accessor: `client.test_cases` · Source: `amazon_bedrock/apis/test_cases.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.test_cases.create_automated_reasoning_policy_test_case

- **Route**: `POST /automated-reasoning-policies/{policyArn}/test-cases`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_automated_reasoning_policy_test_case(policy_arn: str, *, body: AutomatedReasoningPoliciesTestCasesRequest | AutomatedReasoningPoliciesTestCasesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`
- **Params**: `policy_arn` — path `policyArn` · `body` — JSON body
- **Returns (parsed)**: `CreateAutomatedReasoningPolicyTestCaseResponse`
- **Returns (raw)**: `ApiResult[CreateAutomatedReasoningPolicyTestCaseResponse, CreateAutomatedReasoningPolicyTestCaseErrorBody]`
- **Error**: `CreateAutomatedReasoningPolicyTestCaseErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AutomatedReasoningPoliciesTestCasesRequest` | `amazon_bedrock/models/automated_reasoning_policies_test_cases_request.py` |
| `AutomatedReasoningPoliciesTestCasesRequestDict` | `amazon_bedrock/models/automated_reasoning_policies_test_cases_request.py` |
| `CreateAutomatedReasoningPolicyTestCaseResponse` | `amazon_bedrock/models/create_automated_reasoning_policy_test_case_response.py` |
| `CreateAutomatedReasoningPolicyTestCaseErrorBody` | `amazon_bedrock/errors/create_automated_reasoning_policy_test_case_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.test_cases.delete_automated_reasoning_policy_test_case

- **Route**: `DELETE /automated-reasoning-policies/{policyArn}/test-cases/{testCaseId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def delete_automated_reasoning_policy_test_case(policy_arn: str, test_case_id: str, updated_at: RFC3339DateTime, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`, `test_case_id`, `updated_at`
- **Params**: `policy_arn` — path `policyArn` · `test_case_id` — path `testCaseId` · `updated_at` — query `updatedAt`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAutomatedReasoningPolicyTestCaseErrorBody]`
- **Error**: `DeleteAutomatedReasoningPolicyTestCaseErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAutomatedReasoningPolicyTestCaseErrorBody` | `amazon_bedrock/errors/delete_automated_reasoning_policy_test_case_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.test_cases.get_automated_reasoning_policy_test_case

- **Route**: `GET /automated-reasoning-policies/{policyArn}/test-cases/{testCaseId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_automated_reasoning_policy_test_case(policy_arn: str, test_case_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`, `test_case_id`
- **Params**: `policy_arn` — path `policyArn` · `test_case_id` — path `testCaseId`
- **Returns (parsed)**: `GetAutomatedReasoningPolicyTestCaseResponse`
- **Returns (raw)**: `ApiResult[GetAutomatedReasoningPolicyTestCaseResponse, GetAutomatedReasoningPolicyTestCaseErrorBody]`
- **Error**: `GetAutomatedReasoningPolicyTestCaseErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAutomatedReasoningPolicyTestCaseResponse` | `amazon_bedrock/models/get_automated_reasoning_policy_test_case_response.py` |
| `GetAutomatedReasoningPolicyTestCaseErrorBody` | `amazon_bedrock/errors/get_automated_reasoning_policy_test_case_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.test_cases.list_automated_reasoning_policy_test_cases

- **Route**: `GET /automated-reasoning-policies/{policyArn}/test-cases`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_automated_reasoning_policy_test_cases(policy_arn: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`
- **Params**: `policy_arn` — path `policyArn` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAutomatedReasoningPolicyTestCasesResponse`
- **Returns (raw)**: `ApiResult[ListAutomatedReasoningPolicyTestCasesResponse, ListAutomatedReasoningPolicyTestCasesErrorBody]`
- **Error**: `ListAutomatedReasoningPolicyTestCasesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAutomatedReasoningPolicyTestCasesResponse` | `amazon_bedrock/models/list_automated_reasoning_policy_test_cases_response.py` |
| `ListAutomatedReasoningPolicyTestCasesErrorBody` | `amazon_bedrock/errors/list_automated_reasoning_policy_test_cases_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.test_cases.update_automated_reasoning_policy_test_case

- **Route**: `PATCH /automated-reasoning-policies/{policyArn}/test-cases/{testCaseId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def update_automated_reasoning_policy_test_case(policy_arn: str, test_case_id: str, *, body: AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCase | AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCaseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`, `test_case_id`
- **Params**: `policy_arn` — path `policyArn` · `test_case_id` — path `testCaseId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAutomatedReasoningPolicyTestCaseResponse`
- **Returns (raw)**: `ApiResult[UpdateAutomatedReasoningPolicyTestCaseResponse, UpdateAutomatedReasoningPolicyTestCaseErrorBody]`
- **Error**: `UpdateAutomatedReasoningPolicyTestCaseErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCase` | `amazon_bedrock/models/automated_reasoning_policies_test_cases_request_update_automated_reasoning_policy_test_case.py` |
| `AutomatedReasoningPoliciesTestCasesRequestUpdateAutomatedReasoningPolicyTestCaseDict` | `amazon_bedrock/models/automated_reasoning_policies_test_cases_request_update_automated_reasoning_policy_test_case.py` |
| `UpdateAutomatedReasoningPolicyTestCaseResponse` | `amazon_bedrock/models/update_automated_reasoning_policy_test_case_response.py` |
| `UpdateAutomatedReasoningPolicyTestCaseErrorBody` | `amazon_bedrock/errors/update_automated_reasoning_policy_test_case_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

