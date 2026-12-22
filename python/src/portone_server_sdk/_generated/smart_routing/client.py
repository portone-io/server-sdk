from __future__ import annotations
import httpx
import json
from httpx import AsyncClient, Client as SyncClient
from ..._user_agent import USER_AGENT
from typing import Optional
from ..errors import ForbiddenError, InvalidRequestError, UnauthorizedError, UnknownError
from ..common.forbidden_error import _deserialize_forbidden_error
from ..common.invalid_request_error import _deserialize_invalid_request_error
from ..common.unauthorized_error import _deserialize_unauthorized_error
from ..smart_routing.delete_smart_routing_avoided_pg_provider_response import DeleteSmartRoutingAvoidedPgProviderResponse, _deserialize_delete_smart_routing_avoided_pg_provider_response, _serialize_delete_smart_routing_avoided_pg_provider_response
from ..smart_routing.get_smart_routing_avoided_pg_providers_response import GetSmartRoutingAvoidedPgProvidersResponse, _deserialize_get_smart_routing_avoided_pg_providers_response, _serialize_get_smart_routing_avoided_pg_providers_response
from ..common.pg_provider import PgProvider, _deserialize_pg_provider, _serialize_pg_provider
from ..smart_routing.set_smart_routing_avoided_pg_provider_response import SetSmartRoutingAvoidedPgProviderResponse, _deserialize_set_smart_routing_avoided_pg_provider_response, _serialize_set_smart_routing_avoided_pg_provider_response
from ..._api_path import encode_path_parameter
class SmartRoutingClient:
    _secret: str
    _base_url: str
    _store_id: Optional[str]
    _async_client: AsyncClient
    _sync_client: SyncClient

    def __init__(self, *, secret: str, base_url: str = "https://api.portone.io", store_id: Optional[str] = None):
        """
        API Secret을 사용해 포트원 API 클라이언트를 생성합니다.

        Args:
            secret (str): 포트원 API Secret입니다.
            base_url (str, optional): 포트원 REST API 주소입니다. 기본값은 `"https://api.portone.io"`입니다.
            store_id: 하위 상점에 대해 기능을 사용할 때 필요한 하위 상점의 ID입니다.
            """
        self._secret = secret
        self._base_url = base_url
        self._store_id = store_id
        self._async_client = AsyncClient(timeout=60.0)
        self._sync_client = SyncClient(timeout=60.0)
    def get_smart_routing_avoided_pg_providers(
        self,
    ) -> GetSmartRoutingAvoidedPgProvidersResponse:
        """스마트 라우팅 제외 PG사 다건 조회

        현재 적용 중인 스마트 라우팅 제외 PG사를 조회합니다. 제외 만료 시점이 지난 PG사는 포함하지 않습니다.

        대표 상점의 인증 정보로만 호출할 수 있습니다.

        Raises:
            GetSmartRoutingAvoidedPgProvidersError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/smart-routing/avoided-pg-providers",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_smart_routing_avoided_pg_providers_response(response.json())
    async def get_smart_routing_avoided_pg_providers_async(
        self,
    ) -> GetSmartRoutingAvoidedPgProvidersResponse:
        """스마트 라우팅 제외 PG사 다건 조회

        현재 적용 중인 스마트 라우팅 제외 PG사를 조회합니다. 제외 만료 시점이 지난 PG사는 포함하지 않습니다.

        대표 상점의 인증 정보로만 호출할 수 있습니다.

        Raises:
            GetSmartRoutingAvoidedPgProvidersError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/smart-routing/avoided-pg-providers",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_smart_routing_avoided_pg_providers_response(response.json())
    def set_smart_routing_avoided_pg_provider(
        self,
        *,
        pg_provider: PgProvider,
        until: Optional[str] = None,
    ) -> SetSmartRoutingAvoidedPgProviderResponse:
        """스마트 라우팅 제외 PG사 등록

        스마트 라우팅 그룹으로 요청한 결제에서 지정한 PG사를 제외하도록 등록합니다. 고객사의 모든 상점에 적용되며, 이미 등록된 PG사를 다시 등록하면 제외 만료 시점을 입력한 값으로 교체합니다.

        그룹 내 모든 채널이 제외 대상이면 제외하지 않습니다.

        대표 상점의 인증 정보로만 호출할 수 있습니다.

        Args:
            pg_provider (PgProvider):
                PG사
            until (str, optional):
                제외 만료 시점

                현재보다 이후 시점이어야 합니다. 값을 입력하지 않으면 해제할 때까지 제외합니다.
                (RFC 3339 date-time)


        Raises:
            SetSmartRoutingAvoidedPgProviderError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if until is not None:
            request_body["until"] = until
        query = []
        response = self._sync_client.request(
            "PUT",
            f"{self._base_url}/smart-routing/avoided-pg-providers/{encode_path_parameter(pg_provider)}",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
            json=request_body,
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_set_smart_routing_avoided_pg_provider_response(response.json())
    async def set_smart_routing_avoided_pg_provider_async(
        self,
        *,
        pg_provider: PgProvider,
        until: Optional[str] = None,
    ) -> SetSmartRoutingAvoidedPgProviderResponse:
        """스마트 라우팅 제외 PG사 등록

        스마트 라우팅 그룹으로 요청한 결제에서 지정한 PG사를 제외하도록 등록합니다. 고객사의 모든 상점에 적용되며, 이미 등록된 PG사를 다시 등록하면 제외 만료 시점을 입력한 값으로 교체합니다.

        그룹 내 모든 채널이 제외 대상이면 제외하지 않습니다.

        대표 상점의 인증 정보로만 호출할 수 있습니다.

        Args:
            pg_provider (PgProvider):
                PG사
            until (str, optional):
                제외 만료 시점

                현재보다 이후 시점이어야 합니다. 값을 입력하지 않으면 해제할 때까지 제외합니다.
                (RFC 3339 date-time)


        Raises:
            SetSmartRoutingAvoidedPgProviderError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if until is not None:
            request_body["until"] = until
        query = []
        response = await self._async_client.request(
            "PUT",
            f"{self._base_url}/smart-routing/avoided-pg-providers/{encode_path_parameter(pg_provider)}",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
            json=request_body,
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_set_smart_routing_avoided_pg_provider_response(response.json())
    def delete_smart_routing_avoided_pg_provider(
        self,
        *,
        pg_provider: PgProvider,
    ) -> DeleteSmartRoutingAvoidedPgProviderResponse:
        """스마트 라우팅 제외 PG사 해제

        스마트 라우팅 제외 PG사를 해제합니다. 등록되어 있지 않은 PG사를 해제해도 성공합니다.

        대표 상점의 인증 정보로만 호출할 수 있습니다.

        Args:
            pg_provider (PgProvider):
                PG사


        Raises:
            DeleteSmartRoutingAvoidedPgProviderError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        response = self._sync_client.request(
            "DELETE",
            f"{self._base_url}/smart-routing/avoided-pg-providers/{encode_path_parameter(pg_provider)}",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_delete_smart_routing_avoided_pg_provider_response(response.json())
    async def delete_smart_routing_avoided_pg_provider_async(
        self,
        *,
        pg_provider: PgProvider,
    ) -> DeleteSmartRoutingAvoidedPgProviderResponse:
        """스마트 라우팅 제외 PG사 해제

        스마트 라우팅 제외 PG사를 해제합니다. 등록되어 있지 않은 PG사를 해제해도 성공합니다.

        대표 상점의 인증 정보로만 호출할 수 있습니다.

        Args:
            pg_provider (PgProvider):
                PG사


        Raises:
            DeleteSmartRoutingAvoidedPgProviderError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        response = await self._async_client.request(
            "DELETE",
            f"{self._base_url}/smart-routing/avoided-pg-providers/{encode_path_parameter(pg_provider)}",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_delete_smart_routing_avoided_pg_provider_response(response.json())
