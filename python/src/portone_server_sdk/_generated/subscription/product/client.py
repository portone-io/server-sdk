from __future__ import annotations
import httpx
import json
from httpx import AsyncClient, Client as SyncClient
from ...._user_agent import USER_AGENT
from typing import Optional
from ...errors import ForbiddenError, InvalidRequestError, SubscriptionProductAlreadyExistsError, SubscriptionProductArchivedError, SubscriptionProductNotFoundError, UnauthorizedError, UnknownError
from ...common.forbidden_error import _deserialize_forbidden_error
from ...common.invalid_request_error import _deserialize_invalid_request_error
from ...subscription.product.subscription_product_already_exists_error import _deserialize_subscription_product_already_exists_error
from ...common.subscription_product_archived_error import _deserialize_subscription_product_archived_error
from ...common.subscription_product_not_found_error import _deserialize_subscription_product_not_found_error
from ...common.unauthorized_error import _deserialize_unauthorized_error
from ...subscription.product.archive_subscription_product_response import ArchiveSubscriptionProductResponse, _deserialize_archive_subscription_product_response, _serialize_archive_subscription_product_response
from ...subscription.product.create_subscription_product_response import CreateSubscriptionProductResponse, _deserialize_create_subscription_product_response, _serialize_create_subscription_product_response
from ...common.currency import Currency, _deserialize_currency, _serialize_currency
from ...subscription.product.get_subscription_product_response import GetSubscriptionProductResponse, _deserialize_get_subscription_product_response, _serialize_get_subscription_product_response
from ...subscription.product.get_subscription_products_response import GetSubscriptionProductsResponse, _deserialize_get_subscription_products_response, _serialize_get_subscription_products_response
from ...common.map_string import Map_String, _deserialize_map_string, _serialize_map_string
from ...common.page_input import PageInput, _deserialize_page_input, _serialize_page_input
from ...subscription.product.pause_subscription_product_billing_response import PauseSubscriptionProductBillingResponse, _deserialize_pause_subscription_product_billing_response, _serialize_pause_subscription_product_billing_response
from ...subscription.product.resume_subscription_product_billing_response import ResumeSubscriptionProductBillingResponse, _deserialize_resume_subscription_product_billing_response, _serialize_resume_subscription_product_billing_response
from ...common.sort_order import SortOrder, _deserialize_sort_order, _serialize_sort_order
from ...common.subscription_interval import SubscriptionInterval, _deserialize_subscription_interval, _serialize_subscription_interval
from ...subscription.product.subscription_product_pricing_type import SubscriptionProductPricingType, _deserialize_subscription_product_pricing_type, _serialize_subscription_product_pricing_type
from ...subscription.product.subscription_product_sort_by import SubscriptionProductSortBy, _deserialize_subscription_product_sort_by, _serialize_subscription_product_sort_by
from ...common.subscription_product_tax_type import SubscriptionProductTaxType, _deserialize_subscription_product_tax_type, _serialize_subscription_product_tax_type
from ...subscription.product.unarchive_subscription_product_response import UnarchiveSubscriptionProductResponse, _deserialize_unarchive_subscription_product_response, _serialize_unarchive_subscription_product_response
from ...subscription.product.update_subscription_product_response import UpdateSubscriptionProductResponse, _deserialize_update_subscription_product_response, _serialize_update_subscription_product_response
from ...._api_path import encode_path_parameter
class ProductClient:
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
    def get_subscription_products(
        self,
        *,
        page: PageInput,
        archived: Optional[bool] = None,
        archived_only: Optional[bool] = None,
        pricing_types: Optional[list[SubscriptionProductPricingType]] = None,
        tax_types: Optional[list[SubscriptionProductTaxType]] = None,
        billing_paused: Optional[bool] = None,
        metadata: Optional[Map_String] = None,
        sort_by: Optional[SubscriptionProductSortBy] = None,
        sort_order: Optional[SortOrder] = None,
    ) -> GetSubscriptionProductsResponse:
        """구독 상품 다건 조회

        조건에 맞는 구독 상품 리스트를 조회합니다.

        Args:
            page (PageInput):
                페이지 정보
            archived (bool, optional):
                보관한 상품 포함 여부

                미입력이거나 true면 보관한 상품도 포함해 조회하고, false면 보관하지 않은 상품만 조회합니다.
            archived_only (bool, optional):
                보관한 상품만 조회 여부

                true면 보관한 상품만 조회하며, 보관한 상품 포함 여부 입력은 무시합니다.
            pricing_types (list[SubscriptionProductPricingType], optional):
                과금 유형 리스트

                미입력 시 모든 과금 유형을 조회합니다.
            tax_types (list[SubscriptionProductTaxType], optional):
                과세 구분 리스트

                미입력 시 모든 과세 구분을 조회합니다.
            billing_paused (bool, optional):
                청구 중지 여부

                true면 청구가 중지된 상품만, false면 청구 중인 상품만 조회합니다. 미입력 시 모두 조회합니다.
            metadata (Map_String, optional):
                사용자 정의 데이터

                입력한 key-value가 모두 일치하는 상품만 조회합니다.
            sort_by (SubscriptionProductSortBy, optional):
                정렬 기준

                미입력 시 생성 일시입니다. 값이 같은 상품은 생성 일시 내림차순으로 정렬합니다.
            sort_order (SortOrder, optional):
                정렬 방향

                미입력 시 내림차순입니다.


        Raises:
            GetSubscriptionProductsError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["page"] = _serialize_page_input(page)
        if archived is not None:
            request_body["archived"] = archived
        if archived_only is not None:
            request_body["archivedOnly"] = archived_only
        if pricing_types is not None:
            request_body["pricingTypes"] = [_serialize_subscription_product_pricing_type(item) for item in pricing_types]
        if tax_types is not None:
            request_body["taxTypes"] = [_serialize_subscription_product_tax_type(item) for item in tax_types]
        if billing_paused is not None:
            request_body["billingPaused"] = billing_paused
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if sort_by is not None:
            request_body["sortBy"] = _serialize_subscription_product_sort_by(sort_by)
        if sort_order is not None:
            request_body["sortOrder"] = _serialize_sort_order(sort_order)
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/products",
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
        return _deserialize_get_subscription_products_response(response.json())
    async def get_subscription_products_async(
        self,
        *,
        page: PageInput,
        archived: Optional[bool] = None,
        archived_only: Optional[bool] = None,
        pricing_types: Optional[list[SubscriptionProductPricingType]] = None,
        tax_types: Optional[list[SubscriptionProductTaxType]] = None,
        billing_paused: Optional[bool] = None,
        metadata: Optional[Map_String] = None,
        sort_by: Optional[SubscriptionProductSortBy] = None,
        sort_order: Optional[SortOrder] = None,
    ) -> GetSubscriptionProductsResponse:
        """구독 상품 다건 조회

        조건에 맞는 구독 상품 리스트를 조회합니다.

        Args:
            page (PageInput):
                페이지 정보
            archived (bool, optional):
                보관한 상품 포함 여부

                미입력이거나 true면 보관한 상품도 포함해 조회하고, false면 보관하지 않은 상품만 조회합니다.
            archived_only (bool, optional):
                보관한 상품만 조회 여부

                true면 보관한 상품만 조회하며, 보관한 상품 포함 여부 입력은 무시합니다.
            pricing_types (list[SubscriptionProductPricingType], optional):
                과금 유형 리스트

                미입력 시 모든 과금 유형을 조회합니다.
            tax_types (list[SubscriptionProductTaxType], optional):
                과세 구분 리스트

                미입력 시 모든 과세 구분을 조회합니다.
            billing_paused (bool, optional):
                청구 중지 여부

                true면 청구가 중지된 상품만, false면 청구 중인 상품만 조회합니다. 미입력 시 모두 조회합니다.
            metadata (Map_String, optional):
                사용자 정의 데이터

                입력한 key-value가 모두 일치하는 상품만 조회합니다.
            sort_by (SubscriptionProductSortBy, optional):
                정렬 기준

                미입력 시 생성 일시입니다. 값이 같은 상품은 생성 일시 내림차순으로 정렬합니다.
            sort_order (SortOrder, optional):
                정렬 방향

                미입력 시 내림차순입니다.


        Raises:
            GetSubscriptionProductsError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["page"] = _serialize_page_input(page)
        if archived is not None:
            request_body["archived"] = archived
        if archived_only is not None:
            request_body["archivedOnly"] = archived_only
        if pricing_types is not None:
            request_body["pricingTypes"] = [_serialize_subscription_product_pricing_type(item) for item in pricing_types]
        if tax_types is not None:
            request_body["taxTypes"] = [_serialize_subscription_product_tax_type(item) for item in tax_types]
        if billing_paused is not None:
            request_body["billingPaused"] = billing_paused
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if sort_by is not None:
            request_body["sortBy"] = _serialize_subscription_product_sort_by(sort_by)
        if sort_order is not None:
            request_body["sortOrder"] = _serialize_sort_order(sort_order)
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/products",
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
        return _deserialize_get_subscription_products_response(response.json())
    def create_subscription_product(
        self,
        *,
        id: Optional[str] = None,
        name: str,
        description: Optional[str] = None,
        pricing_type: SubscriptionProductPricingType,
        interval: Optional[SubscriptionInterval] = None,
        amount: int,
        currency: Currency,
        tax_type: Optional[SubscriptionProductTaxType] = None,
        metadata: Optional[Map_String] = None,
    ) -> CreateSubscriptionProductResponse:
        """구독 상품 생성

        구독 결제에 사용할 상품을 생성합니다.

        Args:
            id (str, optional):
                상품 아이디

                미입력 시 자동 생성됩니다.
            name (str):
                상품명
            description (str, optional):
                상품 설명
            pricing_type (SubscriptionProductPricingType):
                과금 유형
            interval (SubscriptionInterval, optional):
                청구 주기

                정기 과금 상품에만 입력합니다.
            amount (int):
                상품 가격
            currency (Currency):
                통화

                KRW, USD, JPY만 지원합니다.
            tax_type (SubscriptionProductTaxType, optional):
                과세 구분

                미입력 시 과세입니다.
            metadata (Map_String, optional):
                사용자 정의 데이터


        Raises:
            CreateSubscriptionProductError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if id is not None:
            request_body["id"] = id
        request_body["name"] = name
        if description is not None:
            request_body["description"] = description
        request_body["pricingType"] = _serialize_subscription_product_pricing_type(pricing_type)
        if interval is not None:
            request_body["interval"] = _serialize_subscription_interval(interval)
        request_body["amount"] = amount
        request_body["currency"] = _serialize_currency(currency)
        if tax_type is not None:
            request_body["taxType"] = _serialize_subscription_product_tax_type(tax_type)
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        query = []
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/products",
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
                error = _deserialize_subscription_product_already_exists_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductAlreadyExistsError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_create_subscription_product_response(response.json())
    async def create_subscription_product_async(
        self,
        *,
        id: Optional[str] = None,
        name: str,
        description: Optional[str] = None,
        pricing_type: SubscriptionProductPricingType,
        interval: Optional[SubscriptionInterval] = None,
        amount: int,
        currency: Currency,
        tax_type: Optional[SubscriptionProductTaxType] = None,
        metadata: Optional[Map_String] = None,
    ) -> CreateSubscriptionProductResponse:
        """구독 상품 생성

        구독 결제에 사용할 상품을 생성합니다.

        Args:
            id (str, optional):
                상품 아이디

                미입력 시 자동 생성됩니다.
            name (str):
                상품명
            description (str, optional):
                상품 설명
            pricing_type (SubscriptionProductPricingType):
                과금 유형
            interval (SubscriptionInterval, optional):
                청구 주기

                정기 과금 상품에만 입력합니다.
            amount (int):
                상품 가격
            currency (Currency):
                통화

                KRW, USD, JPY만 지원합니다.
            tax_type (SubscriptionProductTaxType, optional):
                과세 구분

                미입력 시 과세입니다.
            metadata (Map_String, optional):
                사용자 정의 데이터


        Raises:
            CreateSubscriptionProductError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if id is not None:
            request_body["id"] = id
        request_body["name"] = name
        if description is not None:
            request_body["description"] = description
        request_body["pricingType"] = _serialize_subscription_product_pricing_type(pricing_type)
        if interval is not None:
            request_body["interval"] = _serialize_subscription_interval(interval)
        request_body["amount"] = amount
        request_body["currency"] = _serialize_currency(currency)
        if tax_type is not None:
            request_body["taxType"] = _serialize_subscription_product_tax_type(tax_type)
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        query = []
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/products",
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
                error = _deserialize_subscription_product_already_exists_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductAlreadyExistsError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_create_subscription_product_response(response.json())
    def get_subscription_product(
        self,
        *,
        product_id: str,
    ) -> GetSubscriptionProductResponse:
        """구독 상품 조회

        주어진 아이디로 구독 상품을 조회합니다.

        Args:
            product_id (str):
                구독 상품 아이디


        Raises:
            GetSubscriptionProductError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/products/{encode_path_parameter(product_id)}",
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
                error = _deserialize_subscription_product_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_product_response(response.json())
    async def get_subscription_product_async(
        self,
        *,
        product_id: str,
    ) -> GetSubscriptionProductResponse:
        """구독 상품 조회

        주어진 아이디로 구독 상품을 조회합니다.

        Args:
            product_id (str):
                구독 상품 아이디


        Raises:
            GetSubscriptionProductError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/products/{encode_path_parameter(product_id)}",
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
                error = _deserialize_subscription_product_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_product_response(response.json())
    def update_subscription_product(
        self,
        *,
        product_id: str,
        name: Optional[str] = None,
        description: Optional[str] = None,
        amount: Optional[int] = None,
        tax_type: Optional[SubscriptionProductTaxType] = None,
        metadata: Optional[Map_String] = None,
    ) -> UpdateSubscriptionProductResponse:
        """구독 상품 수정

        구독 상품을 수정합니다. 입력하지 않은 필드는 기존 값을 유지하며, 보관된 상품은 수정할 수 없습니다.

        Args:
            product_id (str):
                구독 상품 아이디
            name (str, optional):
                상품명
            description (str, optional):
                상품 설명

                null을 보내면 지웁니다.
            amount (int, optional):
                상품 가격
            tax_type (SubscriptionProductTaxType, optional):
                과세 구분

                변경하면 이후에 생성되는 인보이스부터 반영됩니다.
            metadata (Map_String, optional):
                사용자 정의 데이터

                입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.


        Raises:
            UpdateSubscriptionProductError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if name is not None:
            request_body["name"] = name
        if description is not None:
            request_body["description"] = description
        if amount is not None:
            request_body["amount"] = amount
        if tax_type is not None:
            request_body["taxType"] = _serialize_subscription_product_tax_type(tax_type)
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        query = []
        response = self._sync_client.request(
            "PATCH",
            f"{self._base_url}/products/{encode_path_parameter(product_id)}",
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
                error = _deserialize_subscription_product_archived_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductArchivedError(error)
            try:
                error = _deserialize_subscription_product_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_update_subscription_product_response(response.json())
    async def update_subscription_product_async(
        self,
        *,
        product_id: str,
        name: Optional[str] = None,
        description: Optional[str] = None,
        amount: Optional[int] = None,
        tax_type: Optional[SubscriptionProductTaxType] = None,
        metadata: Optional[Map_String] = None,
    ) -> UpdateSubscriptionProductResponse:
        """구독 상품 수정

        구독 상품을 수정합니다. 입력하지 않은 필드는 기존 값을 유지하며, 보관된 상품은 수정할 수 없습니다.

        Args:
            product_id (str):
                구독 상품 아이디
            name (str, optional):
                상품명
            description (str, optional):
                상품 설명

                null을 보내면 지웁니다.
            amount (int, optional):
                상품 가격
            tax_type (SubscriptionProductTaxType, optional):
                과세 구분

                변경하면 이후에 생성되는 인보이스부터 반영됩니다.
            metadata (Map_String, optional):
                사용자 정의 데이터

                입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.


        Raises:
            UpdateSubscriptionProductError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if name is not None:
            request_body["name"] = name
        if description is not None:
            request_body["description"] = description
        if amount is not None:
            request_body["amount"] = amount
        if tax_type is not None:
            request_body["taxType"] = _serialize_subscription_product_tax_type(tax_type)
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        query = []
        response = await self._async_client.request(
            "PATCH",
            f"{self._base_url}/products/{encode_path_parameter(product_id)}",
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
                error = _deserialize_subscription_product_archived_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductArchivedError(error)
            try:
                error = _deserialize_subscription_product_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_update_subscription_product_response(response.json())
    def archive_subscription_product(
        self,
        *,
        product_id: str,
    ) -> ArchiveSubscriptionProductResponse:
        """구독 상품 보관

        구독 상품을 보관합니다. 보관된 상품은 새 구독에 담을 수 없고, 기존 구독의 청구는 유지됩니다.

        Args:
            product_id (str):
                구독 상품 아이디


        Raises:
            ArchiveSubscriptionProductError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/products/{encode_path_parameter(product_id)}/archive",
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
                error = _deserialize_subscription_product_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_archive_subscription_product_response(response.json())
    async def archive_subscription_product_async(
        self,
        *,
        product_id: str,
    ) -> ArchiveSubscriptionProductResponse:
        """구독 상품 보관

        구독 상품을 보관합니다. 보관된 상품은 새 구독에 담을 수 없고, 기존 구독의 청구는 유지됩니다.

        Args:
            product_id (str):
                구독 상품 아이디


        Raises:
            ArchiveSubscriptionProductError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/products/{encode_path_parameter(product_id)}/archive",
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
                error = _deserialize_subscription_product_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_archive_subscription_product_response(response.json())
    def pause_subscription_product_billing(
        self,
        *,
        product_id: str,
    ) -> PauseSubscriptionProductBillingResponse:
        """구독 상품 청구 중지

        구독 상품의 청구를 중지합니다. 이 상품이 담긴 구독은 해당 회차를 청구하지 않습니다.

        Args:
            product_id (str):
                구독 상품 아이디


        Raises:
            PauseSubscriptionProductBillingError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/products/{encode_path_parameter(product_id)}/pause-billing",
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
                error = _deserialize_subscription_product_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_pause_subscription_product_billing_response(response.json())
    async def pause_subscription_product_billing_async(
        self,
        *,
        product_id: str,
    ) -> PauseSubscriptionProductBillingResponse:
        """구독 상품 청구 중지

        구독 상품의 청구를 중지합니다. 이 상품이 담긴 구독은 해당 회차를 청구하지 않습니다.

        Args:
            product_id (str):
                구독 상품 아이디


        Raises:
            PauseSubscriptionProductBillingError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/products/{encode_path_parameter(product_id)}/pause-billing",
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
                error = _deserialize_subscription_product_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_pause_subscription_product_billing_response(response.json())
    def resume_subscription_product_billing(
        self,
        *,
        product_id: str,
    ) -> ResumeSubscriptionProductBillingResponse:
        """구독 상품 청구 재개

        중지된 구독 상품의 청구를 다시 시작합니다.

        Args:
            product_id (str):
                구독 상품 아이디


        Raises:
            ResumeSubscriptionProductBillingError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/products/{encode_path_parameter(product_id)}/resume-billing",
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
                error = _deserialize_subscription_product_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_resume_subscription_product_billing_response(response.json())
    async def resume_subscription_product_billing_async(
        self,
        *,
        product_id: str,
    ) -> ResumeSubscriptionProductBillingResponse:
        """구독 상품 청구 재개

        중지된 구독 상품의 청구를 다시 시작합니다.

        Args:
            product_id (str):
                구독 상품 아이디


        Raises:
            ResumeSubscriptionProductBillingError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/products/{encode_path_parameter(product_id)}/resume-billing",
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
                error = _deserialize_subscription_product_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_resume_subscription_product_billing_response(response.json())
    def unarchive_subscription_product(
        self,
        *,
        product_id: str,
    ) -> UnarchiveSubscriptionProductResponse:
        """구독 상품 보관 해제

        보관된 구독 상품의 보관을 해제해 다시 새 구독에 담을 수 있게 합니다.

        Args:
            product_id (str):
                구독 상품 아이디


        Raises:
            UnarchiveSubscriptionProductError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/products/{encode_path_parameter(product_id)}/unarchive",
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
                error = _deserialize_subscription_product_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_unarchive_subscription_product_response(response.json())
    async def unarchive_subscription_product_async(
        self,
        *,
        product_id: str,
    ) -> UnarchiveSubscriptionProductResponse:
        """구독 상품 보관 해제

        보관된 구독 상품의 보관을 해제해 다시 새 구독에 담을 수 있게 합니다.

        Args:
            product_id (str):
                구독 상품 아이디


        Raises:
            UnarchiveSubscriptionProductError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/products/{encode_path_parameter(product_id)}/unarchive",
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
                error = _deserialize_subscription_product_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_unarchive_subscription_product_response(response.json())
