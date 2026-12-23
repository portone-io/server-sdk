from __future__ import annotations
import httpx
import json
from httpx import AsyncClient, Client as SyncClient
from ...._user_agent import USER_AGENT
from typing import Optional
from ...errors import ForbiddenError, InvalidRequestError, SubscriptionCustomerHasNoBillingKeyError, SubscriptionInvoiceAlreadyRegeneratedError, SubscriptionInvoiceNotFoundError, SubscriptionInvoiceStatusNotAllowedError, SubscriptionNotFoundError, SubscriptionProductBillingPausedError, SubscriptionProductNotFoundError, SubscriptionStatusNotAllowedError, UnauthorizedError, UnknownError
from ...common.forbidden_error import _deserialize_forbidden_error
from ...common.invalid_request_error import _deserialize_invalid_request_error
from ...common.subscription_customer_has_no_billing_key_error import _deserialize_subscription_customer_has_no_billing_key_error
from ...subscription.invoice.subscription_invoice_already_regenerated_error import _deserialize_subscription_invoice_already_regenerated_error
from ...subscription.invoice.subscription_invoice_not_found_error import _deserialize_subscription_invoice_not_found_error
from ...subscription.invoice.subscription_invoice_status_not_allowed_error import _deserialize_subscription_invoice_status_not_allowed_error
from ...common.subscription_not_found_error import _deserialize_subscription_not_found_error
from ...common.subscription_product_billing_paused_error import _deserialize_subscription_product_billing_paused_error
from ...common.subscription_product_not_found_error import _deserialize_subscription_product_not_found_error
from ...common.subscription_status_not_allowed_error import _deserialize_subscription_status_not_allowed_error
from ...common.unauthorized_error import _deserialize_unauthorized_error
from ...subscription.invoice.cancel_subscription_invoice_response import CancelSubscriptionInvoiceResponse, _deserialize_cancel_subscription_invoice_response, _serialize_cancel_subscription_invoice_response
from ...subscription.invoice.create_subscription_invoice_response import CreateSubscriptionInvoiceResponse, _deserialize_create_subscription_invoice_response, _serialize_create_subscription_invoice_response
from ...subscription.invoice.get_subscription_invoice_response import GetSubscriptionInvoiceResponse, _deserialize_get_subscription_invoice_response, _serialize_get_subscription_invoice_response
from ...subscription.invoice.get_subscription_invoice_stats_response import GetSubscriptionInvoiceStatsResponse, _deserialize_get_subscription_invoice_stats_response, _serialize_get_subscription_invoice_stats_response
from ...subscription.invoice.get_subscription_invoices_all_response import GetSubscriptionInvoicesAllResponse, _deserialize_get_subscription_invoices_all_response, _serialize_get_subscription_invoices_all_response
from ...common.page_input import PageInput, _deserialize_page_input, _serialize_page_input
from ...subscription.invoice.regenerate_subscription_invoice_response import RegenerateSubscriptionInvoiceResponse, _deserialize_regenerate_subscription_invoice_response, _serialize_regenerate_subscription_invoice_response
from ...subscription.invoice.retry_subscription_invoice_response import RetrySubscriptionInvoiceResponse, _deserialize_retry_subscription_invoice_response, _serialize_retry_subscription_invoice_response
from ...subscription.invoice.settle_subscription_invoice_response import SettleSubscriptionInvoiceResponse, _deserialize_settle_subscription_invoice_response, _serialize_settle_subscription_invoice_response
from ...common.sort_order import SortOrder, _deserialize_sort_order, _serialize_sort_order
from ...subscription.invoice.subscription_invoice_filter_input import SubscriptionInvoiceFilterInput, _deserialize_subscription_invoice_filter_input, _serialize_subscription_invoice_filter_input
from ...subscription.invoice.subscription_invoice_item_form import SubscriptionInvoiceItemForm, _deserialize_subscription_invoice_item_form, _serialize_subscription_invoice_item_form
from ...common.subscription_invoice_settlement_method import SubscriptionInvoiceSettlementMethod, _deserialize_subscription_invoice_settlement_method, _serialize_subscription_invoice_settlement_method
from ...subscription.invoice.subscription_invoice_sort_by import SubscriptionInvoiceSortBy, _deserialize_subscription_invoice_sort_by, _serialize_subscription_invoice_sort_by
from ...common.subscription_invoice_status import SubscriptionInvoiceStatus, _deserialize_subscription_invoice_status, _serialize_subscription_invoice_status
from ...._api_path import encode_path_parameter
class InvoiceClient:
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
    def get_subscription_invoices_all(
        self,
        *,
        page: PageInput,
        statuses: Optional[list[SubscriptionInvoiceStatus]] = None,
        filter: Optional[SubscriptionInvoiceFilterInput] = None,
        sort_by: Optional[SubscriptionInvoiceSortBy] = None,
        sort_order: Optional[SortOrder] = None,
    ) -> GetSubscriptionInvoicesAllResponse:
        """구독 인보이스 다건 조회

        상점의 구독 인보이스를 조건에 맞춰 조회합니다. 기본은 생성 일시 역순입니다.

        Args:
            page (PageInput):
                페이지 정보
            statuses (list[SubscriptionInvoiceStatus], optional):
                인보이스 상태 리스트

                미입력 시 모든 상태를 조회합니다.
            filter (SubscriptionInvoiceFilterInput, optional):
                조회 조건
            sort_by (SubscriptionInvoiceSortBy, optional):
                정렬 기준

                미입력 시 조회 기준 시점입니다.
            sort_order (SortOrder, optional):
                정렬 방향

                미입력 시 내림차순입니다.


        Raises:
            GetSubscriptionInvoicesAllError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["page"] = _serialize_page_input(page)
        if statuses is not None:
            request_body["statuses"] = [_serialize_subscription_invoice_status(item) for item in statuses]
        if filter is not None:
            request_body["filter"] = _serialize_subscription_invoice_filter_input(filter)
        if sort_by is not None:
            request_body["sortBy"] = _serialize_subscription_invoice_sort_by(sort_by)
        if sort_order is not None:
            request_body["sortOrder"] = _serialize_sort_order(sort_order)
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/invoices",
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
        return _deserialize_get_subscription_invoices_all_response(response.json())
    async def get_subscription_invoices_all_async(
        self,
        *,
        page: PageInput,
        statuses: Optional[list[SubscriptionInvoiceStatus]] = None,
        filter: Optional[SubscriptionInvoiceFilterInput] = None,
        sort_by: Optional[SubscriptionInvoiceSortBy] = None,
        sort_order: Optional[SortOrder] = None,
    ) -> GetSubscriptionInvoicesAllResponse:
        """구독 인보이스 다건 조회

        상점의 구독 인보이스를 조건에 맞춰 조회합니다. 기본은 생성 일시 역순입니다.

        Args:
            page (PageInput):
                페이지 정보
            statuses (list[SubscriptionInvoiceStatus], optional):
                인보이스 상태 리스트

                미입력 시 모든 상태를 조회합니다.
            filter (SubscriptionInvoiceFilterInput, optional):
                조회 조건
            sort_by (SubscriptionInvoiceSortBy, optional):
                정렬 기준

                미입력 시 조회 기준 시점입니다.
            sort_order (SortOrder, optional):
                정렬 방향

                미입력 시 내림차순입니다.


        Raises:
            GetSubscriptionInvoicesAllError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["page"] = _serialize_page_input(page)
        if statuses is not None:
            request_body["statuses"] = [_serialize_subscription_invoice_status(item) for item in statuses]
        if filter is not None:
            request_body["filter"] = _serialize_subscription_invoice_filter_input(filter)
        if sort_by is not None:
            request_body["sortBy"] = _serialize_subscription_invoice_sort_by(sort_by)
        if sort_order is not None:
            request_body["sortOrder"] = _serialize_sort_order(sort_order)
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/invoices",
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
        return _deserialize_get_subscription_invoices_all_response(response.json())
    def create_subscription_invoice(
        self,
        *,
        subscription_id: str,
        items: list[SubscriptionInvoiceItemForm],
        memo: Optional[str] = None,
    ) -> CreateSubscriptionInvoiceResponse:
        """구독 인보이스 수동 청구

        정기 청구와 별개로 인보이스를 만들어 즉시 결제합니다. 결제 결과는 반환된 인보이스의 상태로 확인합니다.

        Args:
            subscription_id (str):
                구독 아이디
            items (list[SubscriptionInvoiceItemForm]):
                청구 항목

                등록된 상품이나 임의 항목을 담을 수 있습니다.
            memo (str, optional):
                메모


        Raises:
            CreateSubscriptionInvoiceError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["subscriptionId"] = subscription_id
        request_body["items"] = [_serialize_subscription_invoice_item_form(item) for item in items]
        if memo is not None:
            request_body["memo"] = memo
        query = []
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/invoices",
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
                error = _deserialize_subscription_customer_has_no_billing_key_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerHasNoBillingKeyError(error)
            try:
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
            try:
                error = _deserialize_subscription_product_billing_paused_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductBillingPausedError(error)
            try:
                error = _deserialize_subscription_product_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductNotFoundError(error)
            try:
                error = _deserialize_subscription_status_not_allowed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionStatusNotAllowedError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_create_subscription_invoice_response(response.json())
    async def create_subscription_invoice_async(
        self,
        *,
        subscription_id: str,
        items: list[SubscriptionInvoiceItemForm],
        memo: Optional[str] = None,
    ) -> CreateSubscriptionInvoiceResponse:
        """구독 인보이스 수동 청구

        정기 청구와 별개로 인보이스를 만들어 즉시 결제합니다. 결제 결과는 반환된 인보이스의 상태로 확인합니다.

        Args:
            subscription_id (str):
                구독 아이디
            items (list[SubscriptionInvoiceItemForm]):
                청구 항목

                등록된 상품이나 임의 항목을 담을 수 있습니다.
            memo (str, optional):
                메모


        Raises:
            CreateSubscriptionInvoiceError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["subscriptionId"] = subscription_id
        request_body["items"] = [_serialize_subscription_invoice_item_form(item) for item in items]
        if memo is not None:
            request_body["memo"] = memo
        query = []
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/invoices",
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
                error = _deserialize_subscription_customer_has_no_billing_key_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerHasNoBillingKeyError(error)
            try:
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
            try:
                error = _deserialize_subscription_product_billing_paused_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductBillingPausedError(error)
            try:
                error = _deserialize_subscription_product_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductNotFoundError(error)
            try:
                error = _deserialize_subscription_status_not_allowed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionStatusNotAllowedError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_create_subscription_invoice_response(response.json())
    def get_subscription_invoice_stats(
        self,
        *,
        filter: Optional[SubscriptionInvoiceFilterInput] = None,
    ) -> GetSubscriptionInvoiceStatsResponse:
        """구독 인보이스 집계 조회

        목록과 같은 조건으로 인보이스의 상태별 건수와 통화별 금액을 집계합니다. 상태별로 세므로 상태 조건은 받지 않습니다.

        Args:
            filter (SubscriptionInvoiceFilterInput, optional):
                조회 조건


        Raises:
            GetSubscriptionInvoiceStatsError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if filter is not None:
            request_body["filter"] = _serialize_subscription_invoice_filter_input(filter)
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/invoices-stats",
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
        return _deserialize_get_subscription_invoice_stats_response(response.json())
    async def get_subscription_invoice_stats_async(
        self,
        *,
        filter: Optional[SubscriptionInvoiceFilterInput] = None,
    ) -> GetSubscriptionInvoiceStatsResponse:
        """구독 인보이스 집계 조회

        목록과 같은 조건으로 인보이스의 상태별 건수와 통화별 금액을 집계합니다. 상태별로 세므로 상태 조건은 받지 않습니다.

        Args:
            filter (SubscriptionInvoiceFilterInput, optional):
                조회 조건


        Raises:
            GetSubscriptionInvoiceStatsError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if filter is not None:
            request_body["filter"] = _serialize_subscription_invoice_filter_input(filter)
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/invoices-stats",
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
        return _deserialize_get_subscription_invoice_stats_response(response.json())
    def cancel_subscription_invoice(
        self,
        *,
        invoice_id: str,
    ) -> CancelSubscriptionInvoiceResponse:
        """구독 인보이스 취소

        청구를 취소합니다. 결제 실패 상태의 인보이스만 취소할 수 있습니다. 결제 대기·결제 완료·수동 완납·취소 상태에서는 취소할 수 없습니다.

        Args:
            invoice_id (str):
                인보이스 아이디


        Raises:
            CancelSubscriptionInvoiceError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/invoices/{encode_path_parameter(invoice_id)}/cancel",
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
                error = _deserialize_subscription_invoice_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceNotFoundError(error)
            try:
                error = _deserialize_subscription_invoice_status_not_allowed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceStatusNotAllowedError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_cancel_subscription_invoice_response(response.json())
    async def cancel_subscription_invoice_async(
        self,
        *,
        invoice_id: str,
    ) -> CancelSubscriptionInvoiceResponse:
        """구독 인보이스 취소

        청구를 취소합니다. 결제 실패 상태의 인보이스만 취소할 수 있습니다. 결제 대기·결제 완료·수동 완납·취소 상태에서는 취소할 수 없습니다.

        Args:
            invoice_id (str):
                인보이스 아이디


        Raises:
            CancelSubscriptionInvoiceError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/invoices/{encode_path_parameter(invoice_id)}/cancel",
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
                error = _deserialize_subscription_invoice_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceNotFoundError(error)
            try:
                error = _deserialize_subscription_invoice_status_not_allowed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceStatusNotAllowedError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_cancel_subscription_invoice_response(response.json())
    def regenerate_subscription_invoice(
        self,
        *,
        invoice_id: str,
    ) -> RegenerateSubscriptionInvoiceResponse:
        """구독 인보이스 재생성

        취소한 정기 청구 회차를 지금 시점의 상품·할인으로 다시 계산해 새 인보이스로 만들고 결제합니다. 원래 인보이스는 취소된 채로 남습니다. 금액을 그대로 다시 결제하려면 결제 재시도를 사용합니다.

        Args:
            invoice_id (str):
                인보이스 아이디


        Raises:
            RegenerateSubscriptionInvoiceError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/invoices/{encode_path_parameter(invoice_id)}/regenerate",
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
                error = _deserialize_subscription_customer_has_no_billing_key_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerHasNoBillingKeyError(error)
            try:
                error = _deserialize_subscription_invoice_already_regenerated_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceAlreadyRegeneratedError(error)
            try:
                error = _deserialize_subscription_invoice_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceNotFoundError(error)
            try:
                error = _deserialize_subscription_invoice_status_not_allowed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceStatusNotAllowedError(error)
            try:
                error = _deserialize_subscription_status_not_allowed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionStatusNotAllowedError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_regenerate_subscription_invoice_response(response.json())
    async def regenerate_subscription_invoice_async(
        self,
        *,
        invoice_id: str,
    ) -> RegenerateSubscriptionInvoiceResponse:
        """구독 인보이스 재생성

        취소한 정기 청구 회차를 지금 시점의 상품·할인으로 다시 계산해 새 인보이스로 만들고 결제합니다. 원래 인보이스는 취소된 채로 남습니다. 금액을 그대로 다시 결제하려면 결제 재시도를 사용합니다.

        Args:
            invoice_id (str):
                인보이스 아이디


        Raises:
            RegenerateSubscriptionInvoiceError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/invoices/{encode_path_parameter(invoice_id)}/regenerate",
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
                error = _deserialize_subscription_customer_has_no_billing_key_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerHasNoBillingKeyError(error)
            try:
                error = _deserialize_subscription_invoice_already_regenerated_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceAlreadyRegeneratedError(error)
            try:
                error = _deserialize_subscription_invoice_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceNotFoundError(error)
            try:
                error = _deserialize_subscription_invoice_status_not_allowed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceStatusNotAllowedError(error)
            try:
                error = _deserialize_subscription_status_not_allowed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionStatusNotAllowedError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_regenerate_subscription_invoice_response(response.json())
    def retry_subscription_invoice(
        self,
        *,
        invoice_id: str,
    ) -> RetrySubscriptionInvoiceResponse:
        """구독 인보이스 결제 재시도

        결제에 실패한 인보이스를 같은 금액으로 다시 결제합니다.

        Args:
            invoice_id (str):
                인보이스 아이디


        Raises:
            RetrySubscriptionInvoiceError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/invoices/{encode_path_parameter(invoice_id)}/retry",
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
                error = _deserialize_subscription_customer_has_no_billing_key_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerHasNoBillingKeyError(error)
            try:
                error = _deserialize_subscription_invoice_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceNotFoundError(error)
            try:
                error = _deserialize_subscription_invoice_status_not_allowed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceStatusNotAllowedError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_retry_subscription_invoice_response(response.json())
    async def retry_subscription_invoice_async(
        self,
        *,
        invoice_id: str,
    ) -> RetrySubscriptionInvoiceResponse:
        """구독 인보이스 결제 재시도

        결제에 실패한 인보이스를 같은 금액으로 다시 결제합니다.

        Args:
            invoice_id (str):
                인보이스 아이디


        Raises:
            RetrySubscriptionInvoiceError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/invoices/{encode_path_parameter(invoice_id)}/retry",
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
                error = _deserialize_subscription_customer_has_no_billing_key_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerHasNoBillingKeyError(error)
            try:
                error = _deserialize_subscription_invoice_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceNotFoundError(error)
            try:
                error = _deserialize_subscription_invoice_status_not_allowed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceStatusNotAllowedError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_retry_subscription_invoice_response(response.json())
    def settle_subscription_invoice(
        self,
        *,
        invoice_id: str,
        method: SubscriptionInvoiceSettlementMethod,
        paid_at: str,
        depositor_name: Optional[str] = None,
        memo: Optional[str] = None,
    ) -> SettleSubscriptionInvoiceResponse:
        """구독 인보이스 수동 완납

        계좌 입금 등으로 대금을 따로 받은 인보이스를 완납 처리합니다.

        Args:
            invoice_id (str):
                인보이스 아이디
            method (SubscriptionInvoiceSettlementMethod):
                완납 방법
            paid_at (str):
                입금 시각

                실제로 돈을 받은 시각입니다. 지금보다 뒤일 수 없습니다.
                (RFC 3339 date-time)
            depositor_name (str, optional):
                입금자명

                1자 이상 256자 이하입니다.
            memo (str, optional):
                메모

                완납 처리한 경위를 남겨둘 수 있습니다.


        Raises:
            SettleSubscriptionInvoiceError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["method"] = _serialize_subscription_invoice_settlement_method(method)
        request_body["paidAt"] = paid_at
        if depositor_name is not None:
            request_body["depositorName"] = depositor_name
        if memo is not None:
            request_body["memo"] = memo
        query = []
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/invoices/{encode_path_parameter(invoice_id)}/settle",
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
                error = _deserialize_subscription_invoice_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceNotFoundError(error)
            try:
                error = _deserialize_subscription_invoice_status_not_allowed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceStatusNotAllowedError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_settle_subscription_invoice_response(response.json())
    async def settle_subscription_invoice_async(
        self,
        *,
        invoice_id: str,
        method: SubscriptionInvoiceSettlementMethod,
        paid_at: str,
        depositor_name: Optional[str] = None,
        memo: Optional[str] = None,
    ) -> SettleSubscriptionInvoiceResponse:
        """구독 인보이스 수동 완납

        계좌 입금 등으로 대금을 따로 받은 인보이스를 완납 처리합니다.

        Args:
            invoice_id (str):
                인보이스 아이디
            method (SubscriptionInvoiceSettlementMethod):
                완납 방법
            paid_at (str):
                입금 시각

                실제로 돈을 받은 시각입니다. 지금보다 뒤일 수 없습니다.
                (RFC 3339 date-time)
            depositor_name (str, optional):
                입금자명

                1자 이상 256자 이하입니다.
            memo (str, optional):
                메모

                완납 처리한 경위를 남겨둘 수 있습니다.


        Raises:
            SettleSubscriptionInvoiceError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["method"] = _serialize_subscription_invoice_settlement_method(method)
        request_body["paidAt"] = paid_at
        if depositor_name is not None:
            request_body["depositorName"] = depositor_name
        if memo is not None:
            request_body["memo"] = memo
        query = []
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/invoices/{encode_path_parameter(invoice_id)}/settle",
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
                error = _deserialize_subscription_invoice_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceNotFoundError(error)
            try:
                error = _deserialize_subscription_invoice_status_not_allowed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceStatusNotAllowedError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_settle_subscription_invoice_response(response.json())
    def get_subscription_invoice(
        self,
        *,
        invoice_id: str,
    ) -> GetSubscriptionInvoiceResponse:
        """구독 인보이스 조회

        주어진 아이디로 구독 인보이스를 조회합니다.

        Args:
            invoice_id (str):
                인보이스 아이디


        Raises:
            GetSubscriptionInvoiceError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/invoices/{encode_path_parameter(invoice_id)}",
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
                error = _deserialize_subscription_invoice_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_invoice_response(response.json())
    async def get_subscription_invoice_async(
        self,
        *,
        invoice_id: str,
    ) -> GetSubscriptionInvoiceResponse:
        """구독 인보이스 조회

        주어진 아이디로 구독 인보이스를 조회합니다.

        Args:
            invoice_id (str):
                인보이스 아이디


        Raises:
            GetSubscriptionInvoiceError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/invoices/{encode_path_parameter(invoice_id)}",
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
                error = _deserialize_subscription_invoice_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_invoice_response(response.json())
