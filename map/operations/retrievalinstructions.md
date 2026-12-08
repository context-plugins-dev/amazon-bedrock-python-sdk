<!-- Generated file — do not edit; regenerated with the SDK. -->

# Retrievalinstructions — operations

Accessor: `client.retrievalinstructions` · Source: `amazon_bedrock/apis/retrievalinstructions.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.retrievalinstructions.create_retrieval_instruction

- **Route**: `POST /retrievalinstructions/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def create_retrieval_instruction(*, body: RetrievalinstructionsRequest | RetrievalinstructionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateRetrievalInstructionResponse`
- **Returns (raw)**: `ApiResult[CreateRetrievalInstructionResponse, CreateRetrievalInstructionErrorBody]`
- **Error**: `CreateRetrievalInstructionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RetrievalinstructionsRequest` | `amazon_bedrock/models/retrievalinstructions_request.py` |
| `RetrievalinstructionsRequestDict` | `amazon_bedrock/models/retrievalinstructions_request.py` |
| `CreateRetrievalInstructionResponse` | `amazon_bedrock/models/create_retrieval_instruction_response.py` |
| `CreateRetrievalInstructionErrorBody` | `amazon_bedrock/errors/create_retrieval_instruction_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.retrievalinstructions.delete_retrieval_instruction

- **Route**: `DELETE /retrievalinstructions/{retrievalInstructionId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def delete_retrieval_instruction(retrieval_instruction_id: str, *, retrieval_instruction_version: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `retrieval_instruction_id`
- **Params**: `retrieval_instruction_id` — path `retrievalInstructionId` · `retrieval_instruction_version` — query `retrievalInstructionVersion`
- **Returns (parsed)**: `DeleteRetrievalInstructionResponse`
- **Returns (raw)**: `ApiResult[DeleteRetrievalInstructionResponse, DeleteRetrievalInstructionErrorBody]`
- **Error**: `DeleteRetrievalInstructionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRetrievalInstructionResponse` | `amazon_bedrock/models/delete_retrieval_instruction_response.py` |
| `DeleteRetrievalInstructionErrorBody` | `amazon_bedrock/errors/delete_retrieval_instruction_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.retrievalinstructions.get_retrieval_instruction

- **Route**: `GET /retrievalinstructions/{retrievalInstructionId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def get_retrieval_instruction(retrieval_instruction_id: str, *, retrieval_instruction_version: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `retrieval_instruction_id`
- **Params**: `retrieval_instruction_id` — path `retrievalInstructionId` · `retrieval_instruction_version` — query `retrievalInstructionVersion`
- **Returns (parsed)**: `GetRetrievalInstructionResponse`
- **Returns (raw)**: `ApiResult[GetRetrievalInstructionResponse, GetRetrievalInstructionErrorBody]`
- **Error**: `GetRetrievalInstructionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRetrievalInstructionResponse` | `amazon_bedrock/models/get_retrieval_instruction_response.py` |
| `GetRetrievalInstructionErrorBody` | `amazon_bedrock/errors/get_retrieval_instruction_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.retrievalinstructions.list_retrieval_instructions

- **Route**: `GET /retrievalinstructions/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_retrieval_instructions(*, status: StatusListRetrievalInstructionsOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `status` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListRetrievalInstructionsResponse`
- **Returns (raw)**: `ApiResult[ListRetrievalInstructionsResponse, ListRetrievalInstructionsErrorBody]`
- **Error**: `ListRetrievalInstructionsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListRetrievalInstructionsOrStr` | `amazon_bedrock/models/enums/status_list_retrieval_instructions.py` |
| `ListRetrievalInstructionsResponse` | `amazon_bedrock/models/list_retrieval_instructions_response.py` |
| `ListRetrievalInstructionsErrorBody` | `amazon_bedrock/errors/list_retrieval_instructions_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.retrievalinstructions.update_retrieval_instruction

- **Route**: `PUT /retrievalinstructions/{retrievalInstructionId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def update_retrieval_instruction(retrieval_instruction_id: str, *, body: RetrievalinstructionsRequestUpdateRetrievalInstruction | RetrievalinstructionsRequestUpdateRetrievalInstructionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `retrieval_instruction_id`
- **Params**: `retrieval_instruction_id` — path `retrievalInstructionId` · `body` — JSON body
- **Returns (parsed)**: `UpdateRetrievalInstructionResponse`
- **Returns (raw)**: `ApiResult[UpdateRetrievalInstructionResponse, UpdateRetrievalInstructionErrorBody]`
- **Error**: `UpdateRetrievalInstructionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RetrievalinstructionsRequestUpdateRetrievalInstruction` | `amazon_bedrock/models/retrievalinstructions_request_update_retrieval_instruction.py` |
| `RetrievalinstructionsRequestUpdateRetrievalInstructionDict` | `amazon_bedrock/models/retrievalinstructions_request_update_retrieval_instruction.py` |
| `UpdateRetrievalInstructionResponse` | `amazon_bedrock/models/update_retrieval_instruction_response.py` |
| `UpdateRetrievalInstructionErrorBody` | `amazon_bedrock/errors/update_retrieval_instruction_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

