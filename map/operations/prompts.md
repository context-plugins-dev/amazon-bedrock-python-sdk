<!-- Generated file — do not edit; regenerated with the SDK. -->

# Prompts — operations

Accessor: `client.prompts` · Source: `amazon_bedrock/apis/prompts.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.prompts.create_prompt

- **Route**: `POST /prompts/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def create_prompt(*, body: PromptsRequest | PromptsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreatePromptResponse`
- **Returns (raw)**: `ApiResult[CreatePromptResponse, CreatePromptErrorBody]`
- **Error**: `CreatePromptErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PromptsRequest` | `amazon_bedrock/models/prompts_request.py` |
| `PromptsRequestDict` | `amazon_bedrock/models/prompts_request.py` |
| `CreatePromptResponse` | `amazon_bedrock/models/create_prompt_response.py` |
| `CreatePromptErrorBody` | `amazon_bedrock/errors/create_prompt_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.prompts.delete_prompt

- **Route**: `DELETE /prompts/{promptIdentifier}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def delete_prompt(prompt_identifier: str, *, prompt_version: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `prompt_identifier`
- **Params**: `prompt_identifier` — path `promptIdentifier` · `prompt_version` — query `promptVersion`
- **Returns (parsed)**: `DeletePromptResponse`
- **Returns (raw)**: `ApiResult[DeletePromptResponse, DeletePromptErrorBody]`
- **Error**: `DeletePromptErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePromptResponse` | `amazon_bedrock/models/delete_prompt_response.py` |
| `DeletePromptErrorBody` | `amazon_bedrock/errors/delete_prompt_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.prompts.get_prompt

- **Route**: `GET /prompts/{promptIdentifier}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def get_prompt(prompt_identifier: str, *, prompt_version: str | None = None, included_data: IncludedDataOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `prompt_identifier`
- **Params**: `prompt_identifier` — path `promptIdentifier` · `prompt_version` — query `promptVersion` · `included_data` — query `includedData`
- **Returns (parsed)**: `GetPromptResponse`
- **Returns (raw)**: `ApiResult[GetPromptResponse, GetPromptErrorBody]`
- **Error**: `GetPromptErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IncludedDataOrStr` | `amazon_bedrock/models/enums/included_data.py` |
| `GetPromptResponse` | `amazon_bedrock/models/get_prompt_response.py` |
| `GetPromptErrorBody` | `amazon_bedrock/errors/get_prompt_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.prompts.list_prompts

- **Route**: `GET /prompts/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_prompts(*, prompt_identifier: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `prompt_identifier` — query `promptIdentifier` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListPromptsResponse`
- **Returns (raw)**: `ApiResult[ListPromptsResponse, ListPromptsErrorBody]`
- **Error**: `ListPromptsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPromptsResponse` | `amazon_bedrock/models/list_prompts_response.py` |
| `ListPromptsErrorBody` | `amazon_bedrock/errors/list_prompts_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.prompts.update_prompt

- **Route**: `PUT /prompts/{promptIdentifier}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def update_prompt(prompt_identifier: str, *, body: PromptsRequestUpdatePrompt | PromptsRequestUpdatePromptDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `prompt_identifier`
- **Params**: `prompt_identifier` — path `promptIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdatePromptResponse`
- **Returns (raw)**: `ApiResult[UpdatePromptResponse, UpdatePromptErrorBody]`
- **Error**: `UpdatePromptErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PromptsRequestUpdatePrompt` | `amazon_bedrock/models/prompts_request_update_prompt.py` |
| `PromptsRequestUpdatePromptDict` | `amazon_bedrock/models/prompts_request_update_prompt.py` |
| `UpdatePromptResponse` | `amazon_bedrock/models/update_prompt_response.py` |
| `UpdatePromptErrorBody` | `amazon_bedrock/errors/update_prompt_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

