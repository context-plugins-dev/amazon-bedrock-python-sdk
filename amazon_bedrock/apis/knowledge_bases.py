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
from ..errors.associate_agent_knowledge_base_error import (
    AssociateAgentKnowledgeBaseErrorBody,
    associate_agent_knowledge_base_error_mapper,
)
from ..errors.create_knowledge_base_error import CreateKnowledgeBaseErrorBody, create_knowledge_base_error_mapper
from ..errors.delete_knowledge_base_error import DeleteKnowledgeBaseErrorBody, delete_knowledge_base_error_mapper
from ..errors.disassociate_agent_knowledge_base_error import (
    DisassociateAgentKnowledgeBaseErrorBody,
    disassociate_agent_knowledge_base_error_mapper,
)
from ..errors.get_agent_knowledge_base_error import (
    GetAgentKnowledgeBaseErrorBody,
    get_agent_knowledge_base_error_mapper,
)
from ..errors.get_knowledge_base_error import GetKnowledgeBaseErrorBody, get_knowledge_base_error_mapper
from ..errors.list_agent_knowledge_bases_error import (
    ListAgentKnowledgeBasesErrorBody,
    list_agent_knowledge_bases_error_mapper,
)
from ..errors.list_knowledge_bases_error import ListKnowledgeBasesErrorBody, list_knowledge_bases_error_mapper
from ..errors.update_agent_knowledge_base_error import (
    UpdateAgentKnowledgeBaseErrorBody,
    update_agent_knowledge_base_error_mapper,
)
from ..errors.update_knowledge_base_error import UpdateKnowledgeBaseErrorBody, update_knowledge_base_error_mapper
from ..models.agents_agentversions_knowledgebases_knowledge_base_id_request import (
    AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequest,
    AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequestDict,
)
from ..models.agents_agentversions_knowledgebases_request import (
    AgentsAgentversionsKnowledgebasesRequest,
    AgentsAgentversionsKnowledgebasesRequestDict,
)
from ..models.agents_agentversions_knowledgebases_request_list_agent_knowledge_bases import (
    AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBases,
    AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBasesDict,
)
from ..models.associate_agent_knowledge_base_response import AssociateAgentKnowledgeBaseResponse
from ..models.create_knowledge_base_response import CreateKnowledgeBaseResponse
from ..models.delete_knowledge_base_response import DeleteKnowledgeBaseResponse
from ..models.get_agent_knowledge_base_response import GetAgentKnowledgeBaseResponse
from ..models.get_knowledge_base_response import GetKnowledgeBaseResponse
from ..models.knowledgebases_request import KnowledgebasesRequest, KnowledgebasesRequestDict
from ..models.knowledgebases_request_list_knowledge_bases import (
    KnowledgebasesRequestListKnowledgeBases,
    KnowledgebasesRequestListKnowledgeBasesDict,
)
from ..models.knowledgebases_request_update_knowledge_base import (
    KnowledgebasesRequestUpdateKnowledgeBase,
    KnowledgebasesRequestUpdateKnowledgeBaseDict,
)
from ..models.list_agent_knowledge_bases_response import ListAgentKnowledgeBasesResponse
from ..models.list_knowledge_bases_response import ListKnowledgeBasesResponse
from ..models.update_agent_knowledge_base_response import UpdateAgentKnowledgeBaseResponse
from ..models.update_knowledge_base_response import UpdateKnowledgeBaseResponse
from ..server.server import Server


class KnowledgeBases:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = KnowledgeBasesWithRawResponse(client, server, auth)

    def associate_agent_knowledge_base(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: AgentsAgentversionsKnowledgebasesRequest | AgentsAgentversionsKnowledgebasesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateAgentKnowledgeBaseResponse:
        """Associates a knowledge base with an agent. If a knowledge base is associated and its indexState is set to
        Enabled, the agent queries the knowledge base for information to augment its response to the user.

        Args:
            agent_id: The unique identifier of the agent with which you want to associate the knowledge base.
            agent_version: The version of the agent with which you want to associate the knowledge base.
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
            self._with_raw_response.associate_agent_knowledge_base(
                agent_id, agent_version, body=body, request_options=request_options
            ),
        )

    def create_knowledge_base(
        self,
        *,
        body: KnowledgebasesRequest | KnowledgebasesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateKnowledgeBaseResponse:
        """Creates a knowledge base. A knowledge base contains your data sources so that Large Language Models (LLMs)
        can use your data. To create a knowledge base, you must first set up your data sources and configure a supported
        vector store. For more information, see Set up a knowledge base. To create a managed knowledge base, provide a
        managedKnowledgeBaseConfiguration during creation. For more information, see Build a managed knowledge base.
        Provide the name and an optional description. Provide the Amazon Resource Name (ARN) with permissions to create
        a knowledge base in the roleArn field. For managed knowledge bases, set embeddingModelType to MANAGED to use the
        service-managed embedding model, or CUSTOM with an embeddingModelArn to use your own. To use your own KMS key
        for encryption, provide the ARN in serverSideEncryptionConfiguration. No vector store configuration is required
        for managed knowledge bases. For self-managed knowledge bases, provide the embedding model to use in the
        embeddingModelArn field in the knowledgeBaseConfiguration object. For self-managed knowledge bases, provide the
        configuration for your vector store in the storageConfiguration object. For an Amazon OpenSearch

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
        return unwrap(self._with_raw_response.create_knowledge_base(body=body, request_options=request_options))

    def delete_knowledge_base(
        self, knowledge_base_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteKnowledgeBaseResponse:
        """Deletes a knowledge base. Before deleting a knowledge base, you should disassociate the knowledge base from
        any agents that it is associated with by making a DisassociateAgentKnowledgeBase request.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_knowledge_base(knowledge_base_id, request_options=request_options))

    def disassociate_agent_knowledge_base(
        self,
        agent_id: str,
        agent_version: str,
        knowledge_base_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates a knowledge base from an agent.

        Args:
            agent_id: The unique identifier of the agent from which to disassociate the knowledge base.
            agent_version: The version of the agent from which to disassociate the knowledge base.
            knowledge_base_id: The unique identifier of the knowledge base to disassociate.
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
            self._with_raw_response.disassociate_agent_knowledge_base(
                agent_id, agent_version, knowledge_base_id, request_options=request_options
            ),
        )

    def get_agent_knowledge_base(
        self,
        agent_id: str,
        agent_version: str,
        knowledge_base_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAgentKnowledgeBaseResponse:
        """Gets information about a knowledge base associated with an agent.

        Args:
            agent_id: The unique identifier of the agent with which the knowledge base is associated.
            agent_version: The version of the agent with which the knowledge base is associated.
            knowledge_base_id: The unique identifier of the knowledge base associated with the agent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_agent_knowledge_base(
                agent_id, agent_version, knowledge_base_id, request_options=request_options
            ),
        )

    def get_knowledge_base(
        self, knowledge_base_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetKnowledgeBaseResponse:
        """Gets information about a knowledge base.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base you want to get information on.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_knowledge_base(knowledge_base_id, request_options=request_options))

    def list_agent_knowledge_bases(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: (
            AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBases
            | AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBasesDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAgentKnowledgeBasesResponse:
        """Lists knowledge bases associated with an agent and information about each one.

        Args:
            agent_id: The unique identifier of the agent for which to return information about knowledge bases
                associated with it.
            agent_version: The version of the agent for which to return information about knowledge bases associated
                with it.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_agent_knowledge_bases(
                agent_id, agent_version, body=body, request_options=request_options
            ),
        )

    def list_knowledge_bases(
        self,
        *,
        body: KnowledgebasesRequestListKnowledgeBases | KnowledgebasesRequestListKnowledgeBasesDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListKnowledgeBasesResponse:
        """Lists the knowledge bases in an account. The list also includesinformation about each knowledge base.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_knowledge_bases(body=body, request_options=request_options))

    def update_agent_knowledge_base(
        self,
        agent_id: str,
        agent_version: str,
        knowledge_base_id: str,
        *,
        body: (
            AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequest
            | AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAgentKnowledgeBaseResponse:
        """Updates the configuration for a knowledge base that has been associated with an agent.

        Args:
            agent_id: The unique identifier of the agent associated with the knowledge base that you want to update.
            agent_version: The version of the agent associated with the knowledge base that you want to update.
            knowledge_base_id: The unique identifier of the knowledge base that has been associated with an agent.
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
            self._with_raw_response.update_agent_knowledge_base(
                agent_id, agent_version, knowledge_base_id, body=body, request_options=request_options
            ),
        )

    def update_knowledge_base(
        self,
        knowledge_base_id: str,
        *,
        body: KnowledgebasesRequestUpdateKnowledgeBase | KnowledgebasesRequestUpdateKnowledgeBaseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateKnowledgeBaseResponse:
        """Updates the configuration of a knowledge base with the fields that you specify. Because all fields will be
        overwritten, you must include the same values for fields that you want to keep the same. You can change the
        following fields: name description roleArn You can't change the knowledgeBaseConfiguration or
        storageConfiguration fields, so you must specify the same configurations as when you created the knowledge base.
        You can send a GetKnowledgeBase request and copy the same configurations.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to update.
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
            self._with_raw_response.update_knowledge_base(knowledge_base_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> KnowledgeBasesWithRawResponse:
        return self._with_raw_response


class AsyncKnowledgeBases:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncKnowledgeBasesWithRawResponse(client, server, auth)

    async def associate_agent_knowledge_base(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: AgentsAgentversionsKnowledgebasesRequest | AgentsAgentversionsKnowledgebasesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateAgentKnowledgeBaseResponse:
        """Associates a knowledge base with an agent. If a knowledge base is associated and its indexState is set to
        Enabled, the agent queries the knowledge base for information to augment its response to the user.

        Args:
            agent_id: The unique identifier of the agent with which you want to associate the knowledge base.
            agent_version: The version of the agent with which you want to associate the knowledge base.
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
            await self._with_raw_response.associate_agent_knowledge_base(
                agent_id, agent_version, body=body, request_options=request_options
            ),
        )

    async def create_knowledge_base(
        self,
        *,
        body: KnowledgebasesRequest | KnowledgebasesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateKnowledgeBaseResponse:
        """Creates a knowledge base. A knowledge base contains your data sources so that Large Language Models (LLMs)
        can use your data. To create a knowledge base, you must first set up your data sources and configure a supported
        vector store. For more information, see Set up a knowledge base. To create a managed knowledge base, provide a
        managedKnowledgeBaseConfiguration during creation. For more information, see Build a managed knowledge base.
        Provide the name and an optional description. Provide the Amazon Resource Name (ARN) with permissions to create
        a knowledge base in the roleArn field. For managed knowledge bases, set embeddingModelType to MANAGED to use the
        service-managed embedding model, or CUSTOM with an embeddingModelArn to use your own. To use your own KMS key
        for encryption, provide the ARN in serverSideEncryptionConfiguration. No vector store configuration is required
        for managed knowledge bases. For self-managed knowledge bases, provide the embedding model to use in the
        embeddingModelArn field in the knowledgeBaseConfiguration object. For self-managed knowledge bases, provide the
        configuration for your vector store in the storageConfiguration object. For an Amazon OpenSearch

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
        return unwrap(await self._with_raw_response.create_knowledge_base(body=body, request_options=request_options))

    async def delete_knowledge_base(
        self, knowledge_base_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteKnowledgeBaseResponse:
        """Deletes a knowledge base. Before deleting a knowledge base, you should disassociate the knowledge base from
        any agents that it is associated with by making a DisassociateAgentKnowledgeBase request.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to delete.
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
            await self._with_raw_response.delete_knowledge_base(knowledge_base_id, request_options=request_options)
        )

    async def disassociate_agent_knowledge_base(
        self,
        agent_id: str,
        agent_version: str,
        knowledge_base_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates a knowledge base from an agent.

        Args:
            agent_id: The unique identifier of the agent from which to disassociate the knowledge base.
            agent_version: The version of the agent from which to disassociate the knowledge base.
            knowledge_base_id: The unique identifier of the knowledge base to disassociate.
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
            await self._with_raw_response.disassociate_agent_knowledge_base(
                agent_id, agent_version, knowledge_base_id, request_options=request_options
            ),
        )

    async def get_agent_knowledge_base(
        self,
        agent_id: str,
        agent_version: str,
        knowledge_base_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAgentKnowledgeBaseResponse:
        """Gets information about a knowledge base associated with an agent.

        Args:
            agent_id: The unique identifier of the agent with which the knowledge base is associated.
            agent_version: The version of the agent with which the knowledge base is associated.
            knowledge_base_id: The unique identifier of the knowledge base associated with the agent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_agent_knowledge_base(
                agent_id, agent_version, knowledge_base_id, request_options=request_options
            ),
        )

    async def get_knowledge_base(
        self, knowledge_base_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetKnowledgeBaseResponse:
        """Gets information about a knowledge base.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base you want to get information on.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_knowledge_base(knowledge_base_id, request_options=request_options)
        )

    async def list_agent_knowledge_bases(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: (
            AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBases
            | AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBasesDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAgentKnowledgeBasesResponse:
        """Lists knowledge bases associated with an agent and information about each one.

        Args:
            agent_id: The unique identifier of the agent for which to return information about knowledge bases
                associated with it.
            agent_version: The version of the agent for which to return information about knowledge bases associated
                with it.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_agent_knowledge_bases(
                agent_id, agent_version, body=body, request_options=request_options
            ),
        )

    async def list_knowledge_bases(
        self,
        *,
        body: KnowledgebasesRequestListKnowledgeBases | KnowledgebasesRequestListKnowledgeBasesDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListKnowledgeBasesResponse:
        """Lists the knowledge bases in an account. The list also includesinformation about each knowledge base.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_knowledge_bases(body=body, request_options=request_options))

    async def update_agent_knowledge_base(
        self,
        agent_id: str,
        agent_version: str,
        knowledge_base_id: str,
        *,
        body: (
            AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequest
            | AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAgentKnowledgeBaseResponse:
        """Updates the configuration for a knowledge base that has been associated with an agent.

        Args:
            agent_id: The unique identifier of the agent associated with the knowledge base that you want to update.
            agent_version: The version of the agent associated with the knowledge base that you want to update.
            knowledge_base_id: The unique identifier of the knowledge base that has been associated with an agent.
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
            await self._with_raw_response.update_agent_knowledge_base(
                agent_id, agent_version, knowledge_base_id, body=body, request_options=request_options
            ),
        )

    async def update_knowledge_base(
        self,
        knowledge_base_id: str,
        *,
        body: KnowledgebasesRequestUpdateKnowledgeBase | KnowledgebasesRequestUpdateKnowledgeBaseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateKnowledgeBaseResponse:
        """Updates the configuration of a knowledge base with the fields that you specify. Because all fields will be
        overwritten, you must include the same values for fields that you want to keep the same. You can change the
        following fields: name description roleArn You can't change the knowledgeBaseConfiguration or
        storageConfiguration fields, so you must specify the same configurations as when you created the knowledge base.
        You can send a GetKnowledgeBase request and copy the same configurations.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to update.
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
            await self._with_raw_response.update_knowledge_base(
                knowledge_base_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncKnowledgeBasesWithRawResponse:
        return self._with_raw_response


class KnowledgeBasesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_agent_knowledge_base(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: AgentsAgentversionsKnowledgebasesRequest | AgentsAgentversionsKnowledgebasesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateAgentKnowledgeBaseResponse, AssociateAgentKnowledgeBaseErrorBody]:
        """Associates a knowledge base with an agent. If a knowledge base is associated and its indexState is set to
        Enabled, the agent queries the knowledge base for information to augment its response to the user.

        Args:
            agent_id: The unique identifier of the agent with which you want to associate the knowledge base.
            agent_version: The version of the agent with which you want to associate the knowledge base.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/knowledgebases/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentVersion", agent_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AgentsAgentversionsKnowledgebasesRequest | AgentsAgentversionsKnowledgebasesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateAgentKnowledgeBaseResponse],
            error_mapper=associate_agent_knowledge_base_error_mapper,
            request_options=request_options,
        )

    def create_knowledge_base(
        self,
        *,
        body: KnowledgebasesRequest | KnowledgebasesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateKnowledgeBaseResponse, CreateKnowledgeBaseErrorBody]:
        """Creates a knowledge base. A knowledge base contains your data sources so that Large Language Models (LLMs)
        can use your data. To create a knowledge base, you must first set up your data sources and configure a supported
        vector store. For more information, see Set up a knowledge base. To create a managed knowledge base, provide a
        managedKnowledgeBaseConfiguration during creation. For more information, see Build a managed knowledge base.
        Provide the name and an optional description. Provide the Amazon Resource Name (ARN) with permissions to create
        a knowledge base in the roleArn field. For managed knowledge bases, set embeddingModelType to MANAGED to use the
        service-managed embedding model, or CUSTOM with an embeddingModelArn to use your own. To use your own KMS key
        for encryption, provide the ARN in serverSideEncryptionConfiguration. No vector store configuration is required
        for managed knowledge bases. For self-managed knowledge bases, provide the embedding model to use in the
        embeddingModelArn field in the knowledgeBaseConfiguration object. For self-managed knowledge bases, provide the
        configuration for your vector store in the storageConfiguration object. For an Amazon OpenSearch

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/knowledgebases/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[KnowledgebasesRequest | KnowledgebasesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateKnowledgeBaseResponse],
            error_mapper=create_knowledge_base_error_mapper,
            request_options=request_options,
        )

    def delete_knowledge_base(
        self, knowledge_base_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteKnowledgeBaseResponse, DeleteKnowledgeBaseErrorBody]:
        """Deletes a knowledge base. Before deleting a knowledge base, you should disassociate the knowledge base from
        any agents that it is associated with by making a DisassociateAgentKnowledgeBase request.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/knowledgebases/{knowledgeBaseId}"),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteKnowledgeBaseResponse],
            error_mapper=delete_knowledge_base_error_mapper,
            request_options=request_options,
        )

    def disassociate_agent_knowledge_base(
        self,
        agent_id: str,
        agent_version: str,
        knowledge_base_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateAgentKnowledgeBaseErrorBody]:
        """Disassociates a knowledge base from an agent.

        Args:
            agent_id: The unique identifier of the agent from which to disassociate the knowledge base.
            agent_version: The version of the agent from which to disassociate the knowledge base.
            knowledge_base_id: The unique identifier of the knowledge base to disassociate.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/knowledgebases/{knowledgeBaseId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("knowledgeBaseId", knowledge_base_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_agent_knowledge_base_error_mapper,
            request_options=request_options,
        )

    def get_agent_knowledge_base(
        self,
        agent_id: str,
        agent_version: str,
        knowledge_base_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAgentKnowledgeBaseResponse, GetAgentKnowledgeBaseErrorBody]:
        """Gets information about a knowledge base associated with an agent.

        Args:
            agent_id: The unique identifier of the agent with which the knowledge base is associated.
            agent_version: The version of the agent with which the knowledge base is associated.
            knowledge_base_id: The unique identifier of the knowledge base associated with the agent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/knowledgebases/{knowledgeBaseId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("knowledgeBaseId", knowledge_base_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAgentKnowledgeBaseResponse],
            error_mapper=get_agent_knowledge_base_error_mapper,
            request_options=request_options,
        )

    def get_knowledge_base(
        self, knowledge_base_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetKnowledgeBaseResponse, GetKnowledgeBaseErrorBody]:
        """Gets information about a knowledge base.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base you want to get information on.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/knowledgebases/{knowledgeBaseId}"),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetKnowledgeBaseResponse],
            error_mapper=get_knowledge_base_error_mapper,
            request_options=request_options,
        )

    def list_agent_knowledge_bases(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: (
            AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBases
            | AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBasesDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentKnowledgeBasesResponse, ListAgentKnowledgeBasesErrorBody]:
        """Lists knowledge bases associated with an agent and information about each one.

        Args:
            agent_id: The unique identifier of the agent for which to return information about knowledge bases
                associated with it.
            agent_version: The version of the agent for which to return information about knowledge bases associated
                with it.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/knowledgebases/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentVersion", agent_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBases
                    | AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBasesDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAgentKnowledgeBasesResponse],
            error_mapper=list_agent_knowledge_bases_error_mapper,
            request_options=request_options,
        )

    def list_knowledge_bases(
        self,
        *,
        body: KnowledgebasesRequestListKnowledgeBases | KnowledgebasesRequestListKnowledgeBasesDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListKnowledgeBasesResponse, ListKnowledgeBasesErrorBody]:
        """Lists the knowledge bases in an account. The list also includesinformation about each knowledge base.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/knowledgebases/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                KnowledgebasesRequestListKnowledgeBases | KnowledgebasesRequestListKnowledgeBasesDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListKnowledgeBasesResponse],
            error_mapper=list_knowledge_bases_error_mapper,
            request_options=request_options,
        )

    def update_agent_knowledge_base(
        self,
        agent_id: str,
        agent_version: str,
        knowledge_base_id: str,
        *,
        body: (
            AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequest
            | AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAgentKnowledgeBaseResponse, UpdateAgentKnowledgeBaseErrorBody]:
        """Updates the configuration for a knowledge base that has been associated with an agent.

        Args:
            agent_id: The unique identifier of the agent associated with the knowledge base that you want to update.
            agent_version: The version of the agent associated with the knowledge base that you want to update.
            knowledge_base_id: The unique identifier of the knowledge base that has been associated with an agent.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/knowledgebases/{knowledgeBaseId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("knowledgeBaseId", knowledge_base_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequest
                    | AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAgentKnowledgeBaseResponse],
            error_mapper=update_agent_knowledge_base_error_mapper,
            request_options=request_options,
        )

    def update_knowledge_base(
        self,
        knowledge_base_id: str,
        *,
        body: KnowledgebasesRequestUpdateKnowledgeBase | KnowledgebasesRequestUpdateKnowledgeBaseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateKnowledgeBaseResponse, UpdateKnowledgeBaseErrorBody]:
        """Updates the configuration of a knowledge base with the fields that you specify. Because all fields will be
        overwritten, you must include the same values for fields that you want to keep the same. You can change the
        following fields: name description roleArn You can't change the knowledgeBaseConfiguration or
        storageConfiguration fields, so you must specify the same configurations as when you created the knowledge base.
        You can send a GetKnowledgeBase request and copy the same configurations.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/knowledgebases/{knowledgeBaseId}"),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                KnowledgebasesRequestUpdateKnowledgeBase | KnowledgebasesRequestUpdateKnowledgeBaseDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateKnowledgeBaseResponse],
            error_mapper=update_knowledge_base_error_mapper,
            request_options=request_options,
        )


class AsyncKnowledgeBasesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_agent_knowledge_base(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: AgentsAgentversionsKnowledgebasesRequest | AgentsAgentversionsKnowledgebasesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateAgentKnowledgeBaseResponse, AssociateAgentKnowledgeBaseErrorBody]:
        """Associates a knowledge base with an agent. If a knowledge base is associated and its indexState is set to
        Enabled, the agent queries the knowledge base for information to augment its response to the user.

        Args:
            agent_id: The unique identifier of the agent with which you want to associate the knowledge base.
            agent_version: The version of the agent with which you want to associate the knowledge base.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/knowledgebases/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentVersion", agent_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AgentsAgentversionsKnowledgebasesRequest | AgentsAgentversionsKnowledgebasesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateAgentKnowledgeBaseResponse],
            error_mapper=associate_agent_knowledge_base_error_mapper,
            request_options=request_options,
        )

    async def create_knowledge_base(
        self,
        *,
        body: KnowledgebasesRequest | KnowledgebasesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateKnowledgeBaseResponse, CreateKnowledgeBaseErrorBody]:
        """Creates a knowledge base. A knowledge base contains your data sources so that Large Language Models (LLMs)
        can use your data. To create a knowledge base, you must first set up your data sources and configure a supported
        vector store. For more information, see Set up a knowledge base. To create a managed knowledge base, provide a
        managedKnowledgeBaseConfiguration during creation. For more information, see Build a managed knowledge base.
        Provide the name and an optional description. Provide the Amazon Resource Name (ARN) with permissions to create
        a knowledge base in the roleArn field. For managed knowledge bases, set embeddingModelType to MANAGED to use the
        service-managed embedding model, or CUSTOM with an embeddingModelArn to use your own. To use your own KMS key
        for encryption, provide the ARN in serverSideEncryptionConfiguration. No vector store configuration is required
        for managed knowledge bases. For self-managed knowledge bases, provide the embedding model to use in the
        embeddingModelArn field in the knowledgeBaseConfiguration object. For self-managed knowledge bases, provide the
        configuration for your vector store in the storageConfiguration object. For an Amazon OpenSearch

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/knowledgebases/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[KnowledgebasesRequest | KnowledgebasesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateKnowledgeBaseResponse],
            error_mapper=create_knowledge_base_error_mapper,
            request_options=request_options,
        )

    async def delete_knowledge_base(
        self, knowledge_base_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteKnowledgeBaseResponse, DeleteKnowledgeBaseErrorBody]:
        """Deletes a knowledge base. Before deleting a knowledge base, you should disassociate the knowledge base from
        any agents that it is associated with by making a DisassociateAgentKnowledgeBase request.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/knowledgebases/{knowledgeBaseId}"),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteKnowledgeBaseResponse],
            error_mapper=delete_knowledge_base_error_mapper,
            request_options=request_options,
        )

    async def disassociate_agent_knowledge_base(
        self,
        agent_id: str,
        agent_version: str,
        knowledge_base_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateAgentKnowledgeBaseErrorBody]:
        """Disassociates a knowledge base from an agent.

        Args:
            agent_id: The unique identifier of the agent from which to disassociate the knowledge base.
            agent_version: The version of the agent from which to disassociate the knowledge base.
            knowledge_base_id: The unique identifier of the knowledge base to disassociate.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/knowledgebases/{knowledgeBaseId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("knowledgeBaseId", knowledge_base_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_agent_knowledge_base_error_mapper,
            request_options=request_options,
        )

    async def get_agent_knowledge_base(
        self,
        agent_id: str,
        agent_version: str,
        knowledge_base_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAgentKnowledgeBaseResponse, GetAgentKnowledgeBaseErrorBody]:
        """Gets information about a knowledge base associated with an agent.

        Args:
            agent_id: The unique identifier of the agent with which the knowledge base is associated.
            agent_version: The version of the agent with which the knowledge base is associated.
            knowledge_base_id: The unique identifier of the knowledge base associated with the agent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/knowledgebases/{knowledgeBaseId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("knowledgeBaseId", knowledge_base_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAgentKnowledgeBaseResponse],
            error_mapper=get_agent_knowledge_base_error_mapper,
            request_options=request_options,
        )

    async def get_knowledge_base(
        self, knowledge_base_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetKnowledgeBaseResponse, GetKnowledgeBaseErrorBody]:
        """Gets information about a knowledge base.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base you want to get information on.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/knowledgebases/{knowledgeBaseId}"),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetKnowledgeBaseResponse],
            error_mapper=get_knowledge_base_error_mapper,
            request_options=request_options,
        )

    async def list_agent_knowledge_bases(
        self,
        agent_id: str,
        agent_version: str,
        *,
        body: (
            AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBases
            | AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBasesDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAgentKnowledgeBasesResponse, ListAgentKnowledgeBasesErrorBody]:
        """Lists knowledge bases associated with an agent and information about each one.

        Args:
            agent_id: The unique identifier of the agent for which to return information about knowledge bases
                associated with it.
            agent_version: The version of the agent for which to return information about knowledge bases associated
                with it.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/knowledgebases/"
            ),
            path_params=[param[str]("agentId", agent_id), param[str]("agentVersion", agent_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBases
                    | AgentsAgentversionsKnowledgebasesRequestListAgentKnowledgeBasesDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAgentKnowledgeBasesResponse],
            error_mapper=list_agent_knowledge_bases_error_mapper,
            request_options=request_options,
        )

    async def list_knowledge_bases(
        self,
        *,
        body: KnowledgebasesRequestListKnowledgeBases | KnowledgebasesRequestListKnowledgeBasesDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListKnowledgeBasesResponse, ListKnowledgeBasesErrorBody]:
        """Lists the knowledge bases in an account. The list also includesinformation about each knowledge base.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/knowledgebases/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                KnowledgebasesRequestListKnowledgeBases | KnowledgebasesRequestListKnowledgeBasesDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListKnowledgeBasesResponse],
            error_mapper=list_knowledge_bases_error_mapper,
            request_options=request_options,
        )

    async def update_agent_knowledge_base(
        self,
        agent_id: str,
        agent_version: str,
        knowledge_base_id: str,
        *,
        body: (
            AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequest
            | AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAgentKnowledgeBaseResponse, UpdateAgentKnowledgeBaseErrorBody]:
        """Updates the configuration for a knowledge base that has been associated with an agent.

        Args:
            agent_id: The unique identifier of the agent associated with the knowledge base that you want to update.
            agent_version: The version of the agent associated with the knowledge base that you want to update.
            knowledge_base_id: The unique identifier of the knowledge base that has been associated with an agent.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api(
                "/agents/{agentId}/agentversions/{agentVersion}/knowledgebases/{knowledgeBaseId}/"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentVersion", agent_version),
                param[str]("knowledgeBaseId", knowledge_base_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequest
                    | AgentsAgentversionsKnowledgebasesKnowledgeBaseIdRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAgentKnowledgeBaseResponse],
            error_mapper=update_agent_knowledge_base_error_mapper,
            request_options=request_options,
        )

    async def update_knowledge_base(
        self,
        knowledge_base_id: str,
        *,
        body: KnowledgebasesRequestUpdateKnowledgeBase | KnowledgebasesRequestUpdateKnowledgeBaseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateKnowledgeBaseResponse, UpdateKnowledgeBaseErrorBody]:
        """Updates the configuration of a knowledge base with the fields that you specify. Because all fields will be
        overwritten, you must include the same values for fields that you want to keep the same. You can change the
        following fields: name description roleArn You can't change the knowledgeBaseConfiguration or
        storageConfiguration fields, so you must specify the same configurations as when you created the knowledge base.
        You can send a GetKnowledgeBase request and copy the same configurations.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/knowledgebases/{knowledgeBaseId}"),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                KnowledgebasesRequestUpdateKnowledgeBase | KnowledgebasesRequestUpdateKnowledgeBaseDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateKnowledgeBaseResponse],
            error_mapper=update_knowledge_base_error_mapper,
            request_options=request_options,
        )
