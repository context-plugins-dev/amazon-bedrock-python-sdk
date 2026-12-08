<!-- Generated file — do not edit; regenerated with the SDK. -->

# Vpcconfigurations — operations

Accessor: `client.vpcconfigurations` · Source: `amazon_bedrock/apis/vpcconfigurations.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vpcconfigurations.create_vpc_configuration

- **Route**: `POST /knowledgebases/{knowledgeBaseId}/vpcconfigurations/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def create_vpc_configuration(knowledge_base_id: str, *, body: KnowledgebasesVpcconfigurationsRequest | KnowledgebasesVpcconfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `body` — JSON body
- **Returns (parsed)**: `CreateVpcConfigurationResponse`
- **Returns (raw)**: `ApiResult[CreateVpcConfigurationResponse, CreateVpcConfigurationErrorBody]`
- **Error**: `CreateVpcConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KnowledgebasesVpcconfigurationsRequest` | `amazon_bedrock/models/knowledgebases_vpcconfigurations_request.py` |
| `KnowledgebasesVpcconfigurationsRequestDict` | `amazon_bedrock/models/knowledgebases_vpcconfigurations_request.py` |
| `CreateVpcConfigurationResponse` | `amazon_bedrock/models/create_vpc_configuration_response.py` |
| `CreateVpcConfigurationErrorBody` | `amazon_bedrock/errors/create_vpc_configuration_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.vpcconfigurations.delete_vpc_configuration

- **Route**: `DELETE /knowledgebases/{knowledgeBaseId}/vpcconfigurations/{vpcConfigurationId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def delete_vpc_configuration(knowledge_base_id: str, vpc_configuration_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`, `vpc_configuration_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `vpc_configuration_id` — path `vpcConfigurationId`
- **Returns (parsed)**: `DeleteVpcConfigurationResponse`
- **Returns (raw)**: `ApiResult[DeleteVpcConfigurationResponse, DeleteVpcConfigurationErrorBody]`
- **Error**: `DeleteVpcConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteVpcConfigurationResponse` | `amazon_bedrock/models/delete_vpc_configuration_response.py` |
| `DeleteVpcConfigurationErrorBody` | `amazon_bedrock/errors/delete_vpc_configuration_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.vpcconfigurations.get_vpc_configuration

- **Route**: `GET /knowledgebases/{knowledgeBaseId}/vpcconfigurations/{vpcConfigurationId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def get_vpc_configuration(knowledge_base_id: str, vpc_configuration_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`, `vpc_configuration_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `vpc_configuration_id` — path `vpcConfigurationId`
- **Returns (parsed)**: `GetVpcConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetVpcConfigurationResponse, GetVpcConfigurationErrorBody]`
- **Error**: `GetVpcConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetVpcConfigurationResponse` | `amazon_bedrock/models/get_vpc_configuration_response.py` |
| `GetVpcConfigurationErrorBody` | `amazon_bedrock/errors/get_vpc_configuration_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.vpcconfigurations.list_vpc_configurations

- **Route**: `GET /knowledgebases/{knowledgeBaseId}/vpcconfigurations/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_vpc_configurations(knowledge_base_id: str, *, status: StatusListVpcConfigurationsOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `status` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListVpcConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListVpcConfigurationsResponse, ListVpcConfigurationsErrorBody]`
- **Error**: `ListVpcConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListVpcConfigurationsOrStr` | `amazon_bedrock/models/enums/status_list_vpc_configurations.py` |
| `ListVpcConfigurationsResponse` | `amazon_bedrock/models/list_vpc_configurations_response.py` |
| `ListVpcConfigurationsErrorBody` | `amazon_bedrock/errors/list_vpc_configurations_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

