from __future__ import annotations
import httpx
import json
from httpx import AsyncClient, Client as SyncClient
from ..._user_agent import USER_AGENT
from typing import Optional
from ..errors import ForbiddenError, InvalidRequestError, SubscriptionAlreadyExistsError, SubscriptionCurrencyMismatchError, SubscriptionCustomerEmailRequiredError, SubscriptionCustomerHasNoBillingKeyError, SubscriptionCustomerNotFoundError, SubscriptionCustomerNotInTestModeError, SubscriptionDiscountAlreadyAppliedError, SubscriptionDiscountArchivedError, SubscriptionDiscountCurrencyMismatchError, SubscriptionDiscountNotFoundError, SubscriptionDiscountProductsNotInSubscriptionError, SubscriptionDiscountRedeemByPassedError, SubscriptionIntervalMismatchError, SubscriptionNotFoundError, SubscriptionOneTimeProductNotAddableError, SubscriptionProductArchivedError, SubscriptionProductBillingPausedError, SubscriptionProductNotFoundError, SubscriptionStatusNotAllowedError, UnauthorizedError, UnknownError
from ..common.forbidden_error import _deserialize_forbidden_error
from ..common.invalid_request_error import _deserialize_invalid_request_error
from ..common.subscription_already_exists_error import _deserialize_subscription_already_exists_error
from ..common.subscription_currency_mismatch_error import _deserialize_subscription_currency_mismatch_error
from ..common.subscription_customer_email_required_error import _deserialize_subscription_customer_email_required_error
from ..common.subscription_customer_has_no_billing_key_error import _deserialize_subscription_customer_has_no_billing_key_error
from ..common.subscription_customer_not_found_error import _deserialize_subscription_customer_not_found_error
from ..subscription.subscription_customer_not_in_test_mode_error import _deserialize_subscription_customer_not_in_test_mode_error
from ..common.subscription_discount_already_applied_error import _deserialize_subscription_discount_already_applied_error
from ..common.subscription_discount_archived_error import _deserialize_subscription_discount_archived_error
from ..common.subscription_discount_currency_mismatch_error import _deserialize_subscription_discount_currency_mismatch_error
from ..common.subscription_discount_not_found_error import _deserialize_subscription_discount_not_found_error
from ..common.subscription_discount_products_not_in_subscription_error import _deserialize_subscription_discount_products_not_in_subscription_error
from ..common.subscription_discount_redeem_by_passed_error import _deserialize_subscription_discount_redeem_by_passed_error
from ..common.subscription_interval_mismatch_error import _deserialize_subscription_interval_mismatch_error
from ..common.subscription_not_found_error import _deserialize_subscription_not_found_error
from ..subscription.subscription_one_time_product_not_addable_error import _deserialize_subscription_one_time_product_not_addable_error
from ..common.subscription_product_archived_error import _deserialize_subscription_product_archived_error
from ..common.subscription_product_billing_paused_error import _deserialize_subscription_product_billing_paused_error
from ..common.subscription_product_not_found_error import _deserialize_subscription_product_not_found_error
from ..common.subscription_status_not_allowed_error import _deserialize_subscription_status_not_allowed_error
from ..common.unauthorized_error import _deserialize_unauthorized_error
from ..subscription.add_subscription_discount_response import AddSubscriptionDiscountResponse, _deserialize_add_subscription_discount_response, _serialize_add_subscription_discount_response
from ..subscription.cancel_subscription_response import CancelSubscriptionResponse, _deserialize_cancel_subscription_response, _serialize_cancel_subscription_response
from ..subscription.charge_test_subscription_response import ChargeTestSubscriptionResponse, _deserialize_charge_test_subscription_response, _serialize_charge_test_subscription_response
from ..subscription.create_subscription_response import CreateSubscriptionResponse, _deserialize_create_subscription_response, _serialize_create_subscription_response
from ..subscription.get_subscription_discount_usages_response import GetSubscriptionDiscountUsagesResponse, _deserialize_get_subscription_discount_usages_response, _serialize_get_subscription_discount_usages_response
from ..subscription.get_subscription_invoices_response import GetSubscriptionInvoicesResponse, _deserialize_get_subscription_invoices_response, _serialize_get_subscription_invoices_response
from ..subscription.get_subscription_response import GetSubscriptionResponse, _deserialize_get_subscription_response, _serialize_get_subscription_response
from ..subscription.get_subscription_stats_response import GetSubscriptionStatsResponse, _deserialize_get_subscription_stats_response, _serialize_get_subscription_stats_response
from ..subscription.get_subscriptions_response import GetSubscriptionsResponse, _deserialize_get_subscriptions_response, _serialize_get_subscriptions_response
from ..common.map_string import Map_String, _deserialize_map_string, _serialize_map_string
from ..common.page_input import PageInput, _deserialize_page_input, _serialize_page_input
from ..subscription.pause_subscription_response import PauseSubscriptionResponse, _deserialize_pause_subscription_response, _serialize_pause_subscription_response
from ..subscription.pre_register_subscription_response import PreRegisterSubscriptionResponse, _deserialize_pre_register_subscription_response, _serialize_pre_register_subscription_response
from ..subscription.preview_subscription_invoice_response import PreviewSubscriptionInvoiceResponse, _deserialize_preview_subscription_invoice_response, _serialize_preview_subscription_invoice_response
from ..subscription.remove_subscription_discount_response import RemoveSubscriptionDiscountResponse, _deserialize_remove_subscription_discount_response, _serialize_remove_subscription_discount_response
from ..subscription.resume_subscription_response import ResumeSubscriptionResponse, _deserialize_resume_subscription_response, _serialize_resume_subscription_response
from ..common.sort_order import SortOrder, _deserialize_sort_order, _serialize_sort_order
from ..common.subscription_discount_application import SubscriptionDiscountApplication, _deserialize_subscription_discount_application, _serialize_subscription_discount_application
from ..common.subscription_discount_applies_to import SubscriptionDiscountAppliesTo, _deserialize_subscription_discount_applies_to, _serialize_subscription_discount_applies_to
from ..common.subscription_discount_duration import SubscriptionDiscountDuration, _deserialize_subscription_discount_duration, _serialize_subscription_discount_duration
from ..common.subscription_interval_unit import SubscriptionIntervalUnit, _deserialize_subscription_interval_unit, _serialize_subscription_interval_unit
from ..common.subscription_invoice_email_locale import SubscriptionInvoiceEmailLocale, _deserialize_subscription_invoice_email_locale, _serialize_subscription_invoice_email_locale
from ..common.subscription_item import SubscriptionItem, _deserialize_subscription_item, _serialize_subscription_item
from ..subscription.subscription_latest_invoice_status_filter import SubscriptionLatestInvoiceStatusFilter, _deserialize_subscription_latest_invoice_status_filter, _serialize_subscription_latest_invoice_status_filter
from ..common.subscription_payment_options import SubscriptionPaymentOptions, _deserialize_subscription_payment_options, _serialize_subscription_payment_options
from ..subscription.subscription_pre_register_customer_input import SubscriptionPreRegisterCustomerInput, _deserialize_subscription_pre_register_customer_input, _serialize_subscription_pre_register_customer_input
from ..subscription.subscription_sort_by import SubscriptionSortBy, _deserialize_subscription_sort_by, _serialize_subscription_sort_by
from ..common.subscription_status import SubscriptionStatus, _deserialize_subscription_status, _serialize_subscription_status
from ..subscription.update_subscription_body_payment_options import UpdateSubscriptionBodyPaymentOptions, _deserialize_update_subscription_body_payment_options, _serialize_update_subscription_body_payment_options
from ..subscription.update_subscription_response import UpdateSubscriptionResponse, _deserialize_update_subscription_response, _serialize_update_subscription_response
from ..._api_path import encode_path_parameter
from .customer.client import CustomerClient
from .discount.client import DiscountClient
from .invoice_email_template.client import InvoiceEmailTemplateClient
from .invoice.client import InvoiceClient
from .product.client import ProductClient
class SubscriptionClient:
    _secret: str
    _base_url: str
    _store_id: Optional[str]
    _async_client: AsyncClient
    _sync_client: SyncClient
    customer: CustomerClient
    discount: DiscountClient
    invoice_email_template: InvoiceEmailTemplateClient
    invoice: InvoiceClient
    product: ProductClient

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
        self.customer = CustomerClient(secret=secret, base_url=base_url, store_id=store_id)
        self.discount = DiscountClient(secret=secret, base_url=base_url, store_id=store_id)
        self.invoice_email_template = InvoiceEmailTemplateClient(secret=secret, base_url=base_url, store_id=store_id)
        self.invoice = InvoiceClient(secret=secret, base_url=base_url, store_id=store_id)
        self.product = ProductClient(secret=secret, base_url=base_url, store_id=store_id)
    def get_subscriptions(
        self,
        *,
        page: PageInput,
        status: Optional[SubscriptionStatus] = None,
        customer_id: Optional[str] = None,
        metadata: Optional[Map_String] = None,
        statuses: Optional[list[SubscriptionStatus]] = None,
        interval_units: Optional[list[SubscriptionIntervalUnit]] = None,
        latest_invoice_statuses: Optional[list[SubscriptionLatestInvoiceStatusFilter]] = None,
        sort_by: Optional[SubscriptionSortBy] = None,
        sort_order: Optional[SortOrder] = None,
    ) -> GetSubscriptionsResponse:
        """구독 다건 조회

        조건에 맞는 구독 리스트를 조회합니다.

        Args:
            page (PageInput):
                페이지 정보
            status (SubscriptionStatus, optional):
                구독 상태

                구독 상태 리스트와 함께 입력할 수 없습니다.
            customer_id (str, optional):
                고객 아이디
            metadata (Map_String, optional):
                사용자 정의 데이터

                입력한 key-value가 모두 일치하는 구독만 조회합니다.
            statuses (list[SubscriptionStatus], optional):
                구독 상태 리스트

                미입력 시 모든 상태를 조회합니다. 구독 상태와 함께 입력할 수 없습니다.
            interval_units (list[SubscriptionIntervalUnit], optional):
                청구 주기 단위 리스트

                미입력 시 모든 청구 주기를 조회합니다. 청구 주기가 없는 구독은 이 조건을 입력하면 조회되지 않습니다.
            latest_invoice_statuses (list[SubscriptionLatestInvoiceStatusFilter], optional):
                마지막 인보이스 상태 리스트

                미입력 시 마지막 인보이스 상태와 관계없이 조회합니다.
            sort_by (SubscriptionSortBy, optional):
                정렬 기준

                미입력 시 생성 일시입니다. 값이 없는 구독은 정렬 방향과 관계없이 맨 뒤에 오고, 값이 같은 구독은 생성 일시 내림차순으로 정렬합니다.
            sort_order (SortOrder, optional):
                정렬 방향

                미입력 시 내림차순입니다.


        Raises:
            GetSubscriptionsError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["page"] = _serialize_page_input(page)
        if status is not None:
            request_body["status"] = _serialize_subscription_status(status)
        if customer_id is not None:
            request_body["customerId"] = customer_id
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if statuses is not None:
            request_body["statuses"] = [_serialize_subscription_status(item) for item in statuses]
        if interval_units is not None:
            request_body["intervalUnits"] = [_serialize_subscription_interval_unit(item) for item in interval_units]
        if latest_invoice_statuses is not None:
            request_body["latestInvoiceStatuses"] = [_serialize_subscription_latest_invoice_status_filter(item) for item in latest_invoice_statuses]
        if sort_by is not None:
            request_body["sortBy"] = _serialize_subscription_sort_by(sort_by)
        if sort_order is not None:
            request_body["sortOrder"] = _serialize_sort_order(sort_order)
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/subscriptions",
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
        return _deserialize_get_subscriptions_response(response.json())
    async def get_subscriptions_async(
        self,
        *,
        page: PageInput,
        status: Optional[SubscriptionStatus] = None,
        customer_id: Optional[str] = None,
        metadata: Optional[Map_String] = None,
        statuses: Optional[list[SubscriptionStatus]] = None,
        interval_units: Optional[list[SubscriptionIntervalUnit]] = None,
        latest_invoice_statuses: Optional[list[SubscriptionLatestInvoiceStatusFilter]] = None,
        sort_by: Optional[SubscriptionSortBy] = None,
        sort_order: Optional[SortOrder] = None,
    ) -> GetSubscriptionsResponse:
        """구독 다건 조회

        조건에 맞는 구독 리스트를 조회합니다.

        Args:
            page (PageInput):
                페이지 정보
            status (SubscriptionStatus, optional):
                구독 상태

                구독 상태 리스트와 함께 입력할 수 없습니다.
            customer_id (str, optional):
                고객 아이디
            metadata (Map_String, optional):
                사용자 정의 데이터

                입력한 key-value가 모두 일치하는 구독만 조회합니다.
            statuses (list[SubscriptionStatus], optional):
                구독 상태 리스트

                미입력 시 모든 상태를 조회합니다. 구독 상태와 함께 입력할 수 없습니다.
            interval_units (list[SubscriptionIntervalUnit], optional):
                청구 주기 단위 리스트

                미입력 시 모든 청구 주기를 조회합니다. 청구 주기가 없는 구독은 이 조건을 입력하면 조회되지 않습니다.
            latest_invoice_statuses (list[SubscriptionLatestInvoiceStatusFilter], optional):
                마지막 인보이스 상태 리스트

                미입력 시 마지막 인보이스 상태와 관계없이 조회합니다.
            sort_by (SubscriptionSortBy, optional):
                정렬 기준

                미입력 시 생성 일시입니다. 값이 없는 구독은 정렬 방향과 관계없이 맨 뒤에 오고, 값이 같은 구독은 생성 일시 내림차순으로 정렬합니다.
            sort_order (SortOrder, optional):
                정렬 방향

                미입력 시 내림차순입니다.


        Raises:
            GetSubscriptionsError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["page"] = _serialize_page_input(page)
        if status is not None:
            request_body["status"] = _serialize_subscription_status(status)
        if customer_id is not None:
            request_body["customerId"] = customer_id
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if statuses is not None:
            request_body["statuses"] = [_serialize_subscription_status(item) for item in statuses]
        if interval_units is not None:
            request_body["intervalUnits"] = [_serialize_subscription_interval_unit(item) for item in interval_units]
        if latest_invoice_statuses is not None:
            request_body["latestInvoiceStatuses"] = [_serialize_subscription_latest_invoice_status_filter(item) for item in latest_invoice_statuses]
        if sort_by is not None:
            request_body["sortBy"] = _serialize_subscription_sort_by(sort_by)
        if sort_order is not None:
            request_body["sortOrder"] = _serialize_sort_order(sort_order)
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/subscriptions",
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
        return _deserialize_get_subscriptions_response(response.json())
    def create_subscription(
        self,
        *,
        id: Optional[str] = None,
        customer_id: str,
        items: list[SubscriptionItem],
        discounts: Optional[list[SubscriptionDiscountApplication]] = None,
        bill_start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        send_invoice_email: Optional[bool] = None,
        metadata: Optional[Map_String] = None,
        payment_options: Optional[SubscriptionPaymentOptions] = None,
        memo: Optional[str] = None,
        invoice_email_locale: Optional[SubscriptionInvoiceEmailLocale] = None,
    ) -> CreateSubscriptionResponse:
        """구독 생성

        이미 등록된 고객에게 구독을 추가합니다. 청구 시작일이 오늘이면 첫 인보이스를 즉시 결제합니다.

        Args:
            id (str, optional):
                구독 아이디

                미입력 시 자동 생성됩니다.
            customer_id (str):
                고객 아이디
            items (list[SubscriptionItem]):
                구독 항목

                정기 과금 상품이 하나 이상 있어야 합니다.
            discounts (list[SubscriptionDiscountApplication], optional):
                붙일 할인

                할인마다 적용 범위와 지속 방식을 정합니다.
            bill_start_date (str, optional):
                청구 시작일

                미입력 시 오늘입니다. 지난 날짜는 입력할 수 없습니다.
                (yyyy-MM-dd)
            end_date (str, optional):
                구독 종료일

                구독이 끝나는 날로, 청구 시작일보다 뒤여야 합니다. 이날과 그 뒤로는 청구하지 않습니다. 미입력 시 무기한입니다.
                (yyyy-MM-dd)
            send_invoice_email (bool, optional):
                인보이스 메일 발송 여부

                미입력 시 고객 이메일이 있으면 발송합니다.
            metadata (Map_String, optional):
                사용자 정의 데이터
            payment_options (SubscriptionPaymentOptions, optional):
                결제 옵션

                매 회차 결제 요청에 그대로 실립니다. 미입력 시 모두 비어 있습니다.
            memo (str, optional):
                메모

                고객사 내부 메모입니다.
            invoice_email_locale (SubscriptionInvoiceEmailLocale, optional):
                인보이스 메일 언어

                결제 결과 메일을 보낼 언어입니다. 미입력 시 한국어로 보냅니다. 결제 옵션의 언어와는 무관합니다.


        Raises:
            CreateSubscriptionError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if id is not None:
            request_body["id"] = id
        request_body["customerId"] = customer_id
        request_body["items"] = [_serialize_subscription_item(item) for item in items]
        if discounts is not None:
            request_body["discounts"] = [_serialize_subscription_discount_application(item) for item in discounts]
        if bill_start_date is not None:
            request_body["billStartDate"] = bill_start_date
        if end_date is not None:
            request_body["endDate"] = end_date
        if send_invoice_email is not None:
            request_body["sendInvoiceEmail"] = send_invoice_email
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if payment_options is not None:
            request_body["paymentOptions"] = _serialize_subscription_payment_options(payment_options)
        if memo is not None:
            request_body["memo"] = memo
        if invoice_email_locale is not None:
            request_body["invoiceEmailLocale"] = _serialize_subscription_invoice_email_locale(invoice_email_locale)
        query = []
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/subscriptions",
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
                error = _deserialize_subscription_already_exists_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionAlreadyExistsError(error)
            try:
                error = _deserialize_subscription_currency_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCurrencyMismatchError(error)
            try:
                error = _deserialize_subscription_customer_email_required_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerEmailRequiredError(error)
            try:
                error = _deserialize_subscription_customer_has_no_billing_key_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerHasNoBillingKeyError(error)
            try:
                error = _deserialize_subscription_customer_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerNotFoundError(error)
            try:
                error = _deserialize_subscription_discount_already_applied_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountAlreadyAppliedError(error)
            try:
                error = _deserialize_subscription_discount_archived_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountArchivedError(error)
            try:
                error = _deserialize_subscription_discount_currency_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountCurrencyMismatchError(error)
            try:
                error = _deserialize_subscription_discount_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountNotFoundError(error)
            try:
                error = _deserialize_subscription_discount_products_not_in_subscription_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountProductsNotInSubscriptionError(error)
            try:
                error = _deserialize_subscription_discount_redeem_by_passed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountRedeemByPassedError(error)
            try:
                error = _deserialize_subscription_interval_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionIntervalMismatchError(error)
            try:
                error = _deserialize_subscription_product_archived_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductArchivedError(error)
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
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_create_subscription_response(response.json())
    async def create_subscription_async(
        self,
        *,
        id: Optional[str] = None,
        customer_id: str,
        items: list[SubscriptionItem],
        discounts: Optional[list[SubscriptionDiscountApplication]] = None,
        bill_start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        send_invoice_email: Optional[bool] = None,
        metadata: Optional[Map_String] = None,
        payment_options: Optional[SubscriptionPaymentOptions] = None,
        memo: Optional[str] = None,
        invoice_email_locale: Optional[SubscriptionInvoiceEmailLocale] = None,
    ) -> CreateSubscriptionResponse:
        """구독 생성

        이미 등록된 고객에게 구독을 추가합니다. 청구 시작일이 오늘이면 첫 인보이스를 즉시 결제합니다.

        Args:
            id (str, optional):
                구독 아이디

                미입력 시 자동 생성됩니다.
            customer_id (str):
                고객 아이디
            items (list[SubscriptionItem]):
                구독 항목

                정기 과금 상품이 하나 이상 있어야 합니다.
            discounts (list[SubscriptionDiscountApplication], optional):
                붙일 할인

                할인마다 적용 범위와 지속 방식을 정합니다.
            bill_start_date (str, optional):
                청구 시작일

                미입력 시 오늘입니다. 지난 날짜는 입력할 수 없습니다.
                (yyyy-MM-dd)
            end_date (str, optional):
                구독 종료일

                구독이 끝나는 날로, 청구 시작일보다 뒤여야 합니다. 이날과 그 뒤로는 청구하지 않습니다. 미입력 시 무기한입니다.
                (yyyy-MM-dd)
            send_invoice_email (bool, optional):
                인보이스 메일 발송 여부

                미입력 시 고객 이메일이 있으면 발송합니다.
            metadata (Map_String, optional):
                사용자 정의 데이터
            payment_options (SubscriptionPaymentOptions, optional):
                결제 옵션

                매 회차 결제 요청에 그대로 실립니다. 미입력 시 모두 비어 있습니다.
            memo (str, optional):
                메모

                고객사 내부 메모입니다.
            invoice_email_locale (SubscriptionInvoiceEmailLocale, optional):
                인보이스 메일 언어

                결제 결과 메일을 보낼 언어입니다. 미입력 시 한국어로 보냅니다. 결제 옵션의 언어와는 무관합니다.


        Raises:
            CreateSubscriptionError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if id is not None:
            request_body["id"] = id
        request_body["customerId"] = customer_id
        request_body["items"] = [_serialize_subscription_item(item) for item in items]
        if discounts is not None:
            request_body["discounts"] = [_serialize_subscription_discount_application(item) for item in discounts]
        if bill_start_date is not None:
            request_body["billStartDate"] = bill_start_date
        if end_date is not None:
            request_body["endDate"] = end_date
        if send_invoice_email is not None:
            request_body["sendInvoiceEmail"] = send_invoice_email
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if payment_options is not None:
            request_body["paymentOptions"] = _serialize_subscription_payment_options(payment_options)
        if memo is not None:
            request_body["memo"] = memo
        if invoice_email_locale is not None:
            request_body["invoiceEmailLocale"] = _serialize_subscription_invoice_email_locale(invoice_email_locale)
        query = []
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/subscriptions",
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
                error = _deserialize_subscription_already_exists_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionAlreadyExistsError(error)
            try:
                error = _deserialize_subscription_currency_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCurrencyMismatchError(error)
            try:
                error = _deserialize_subscription_customer_email_required_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerEmailRequiredError(error)
            try:
                error = _deserialize_subscription_customer_has_no_billing_key_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerHasNoBillingKeyError(error)
            try:
                error = _deserialize_subscription_customer_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerNotFoundError(error)
            try:
                error = _deserialize_subscription_discount_already_applied_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountAlreadyAppliedError(error)
            try:
                error = _deserialize_subscription_discount_archived_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountArchivedError(error)
            try:
                error = _deserialize_subscription_discount_currency_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountCurrencyMismatchError(error)
            try:
                error = _deserialize_subscription_discount_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountNotFoundError(error)
            try:
                error = _deserialize_subscription_discount_products_not_in_subscription_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountProductsNotInSubscriptionError(error)
            try:
                error = _deserialize_subscription_discount_redeem_by_passed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountRedeemByPassedError(error)
            try:
                error = _deserialize_subscription_interval_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionIntervalMismatchError(error)
            try:
                error = _deserialize_subscription_product_archived_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductArchivedError(error)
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
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_create_subscription_response(response.json())
    def get_subscription_stats(
        self,
        *,
        customer_id: Optional[str] = None,
        metadata: Optional[Map_String] = None,
        interval_units: Optional[list[SubscriptionIntervalUnit]] = None,
        latest_invoice_statuses: Optional[list[SubscriptionLatestInvoiceStatusFilter]] = None,
    ) -> GetSubscriptionStatsResponse:
        """구독 집계 조회

        목록과 같은 조건으로 구독의 상태별 건수를 집계합니다. 상태별로 세므로 상태 조건은 받지 않습니다.

        Args:
            customer_id (str, optional):
                고객 아이디
            metadata (Map_String, optional):
                사용자 정의 데이터

                입력한 key-value가 모두 일치하는 구독만 셉니다.
            interval_units (list[SubscriptionIntervalUnit], optional):
                청구 주기 단위 리스트

                미입력 시 모든 청구 주기를 셉니다. 청구 주기가 없는 구독은 이 조건을 입력하면 세지 않습니다.
            latest_invoice_statuses (list[SubscriptionLatestInvoiceStatusFilter], optional):
                마지막 인보이스 상태 리스트

                미입력 시 마지막 인보이스 상태와 관계없이 셉니다.


        Raises:
            GetSubscriptionStatsError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if customer_id is not None:
            request_body["customerId"] = customer_id
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if interval_units is not None:
            request_body["intervalUnits"] = [_serialize_subscription_interval_unit(item) for item in interval_units]
        if latest_invoice_statuses is not None:
            request_body["latestInvoiceStatuses"] = [_serialize_subscription_latest_invoice_status_filter(item) for item in latest_invoice_statuses]
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/subscriptions-stats",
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
        return _deserialize_get_subscription_stats_response(response.json())
    async def get_subscription_stats_async(
        self,
        *,
        customer_id: Optional[str] = None,
        metadata: Optional[Map_String] = None,
        interval_units: Optional[list[SubscriptionIntervalUnit]] = None,
        latest_invoice_statuses: Optional[list[SubscriptionLatestInvoiceStatusFilter]] = None,
    ) -> GetSubscriptionStatsResponse:
        """구독 집계 조회

        목록과 같은 조건으로 구독의 상태별 건수를 집계합니다. 상태별로 세므로 상태 조건은 받지 않습니다.

        Args:
            customer_id (str, optional):
                고객 아이디
            metadata (Map_String, optional):
                사용자 정의 데이터

                입력한 key-value가 모두 일치하는 구독만 셉니다.
            interval_units (list[SubscriptionIntervalUnit], optional):
                청구 주기 단위 리스트

                미입력 시 모든 청구 주기를 셉니다. 청구 주기가 없는 구독은 이 조건을 입력하면 세지 않습니다.
            latest_invoice_statuses (list[SubscriptionLatestInvoiceStatusFilter], optional):
                마지막 인보이스 상태 리스트

                미입력 시 마지막 인보이스 상태와 관계없이 셉니다.


        Raises:
            GetSubscriptionStatsError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if customer_id is not None:
            request_body["customerId"] = customer_id
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if interval_units is not None:
            request_body["intervalUnits"] = [_serialize_subscription_interval_unit(item) for item in interval_units]
        if latest_invoice_statuses is not None:
            request_body["latestInvoiceStatuses"] = [_serialize_subscription_latest_invoice_status_filter(item) for item in latest_invoice_statuses]
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/subscriptions-stats",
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
        return _deserialize_get_subscription_stats_response(response.json())
    def pre_register_subscription(
        self,
        *,
        id: Optional[str] = None,
        customer: SubscriptionPreRegisterCustomerInput,
        items: list[SubscriptionItem],
        discounts: Optional[list[SubscriptionDiscountApplication]] = None,
        end_date: Optional[str] = None,
        send_invoice_email: Optional[bool] = None,
        metadata: Optional[Map_String] = None,
        payment_options: Optional[SubscriptionPaymentOptions] = None,
        memo: Optional[str] = None,
        invoice_email_locale: Optional[SubscriptionInvoiceEmailLocale] = None,
    ) -> PreRegisterSubscriptionResponse:
        """구독 사전 등록

        결제수단 없이 구독을 미리 만듭니다. 구독 등록 SDK로 결제수단이 등록되면 그 시점에 구독이 시작되고 첫 회차를 결제합니다. 그 전까지 구독은 INCOMPLETE 상태이며 시작일이 없습니다. 고객이 없으면 함께 만들고, 있으면 입력한 필드만 갱신합니다.

        Args:
            id (str, optional):
                구독 아이디

                미입력 시 자동 생성됩니다.
            customer (SubscriptionPreRegisterCustomerInput):
                구독 고객
            items (list[SubscriptionItem]):
                구독 항목

                정기 과금 상품이 하나 이상 있어야 합니다.
            discounts (list[SubscriptionDiscountApplication], optional):
                붙일 할인

                할인마다 적용 범위와 지속 방식을 정합니다.
            end_date (str, optional):
                구독 종료일

                구독이 끝나는 날로, 오늘보다 뒤여야 합니다. 이날이 되면 구독 등록을 할 수 없습니다. 미입력 시 무기한입니다.
                (yyyy-MM-dd)
            send_invoice_email (bool, optional):
                인보이스 메일 발송 여부

                미입력 시 고객 이메일이 있으면 발송합니다.
            metadata (Map_String, optional):
                사용자 정의 데이터
            payment_options (SubscriptionPaymentOptions, optional):
                결제 옵션

                매 회차 결제 요청에 그대로 실립니다. 미입력 시 모두 비어 있습니다.
            memo (str, optional):
                메모

                고객사 내부 메모입니다.
            invoice_email_locale (SubscriptionInvoiceEmailLocale, optional):
                인보이스 메일 언어

                결제 결과 메일을 보낼 언어입니다. 미입력 시 한국어로 보냅니다. 결제 옵션의 언어와는 무관합니다.


        Raises:
            PreRegisterSubscriptionError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if id is not None:
            request_body["id"] = id
        request_body["customer"] = _serialize_subscription_pre_register_customer_input(customer)
        request_body["items"] = [_serialize_subscription_item(item) for item in items]
        if discounts is not None:
            request_body["discounts"] = [_serialize_subscription_discount_application(item) for item in discounts]
        if end_date is not None:
            request_body["endDate"] = end_date
        if send_invoice_email is not None:
            request_body["sendInvoiceEmail"] = send_invoice_email
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if payment_options is not None:
            request_body["paymentOptions"] = _serialize_subscription_payment_options(payment_options)
        if memo is not None:
            request_body["memo"] = memo
        if invoice_email_locale is not None:
            request_body["invoiceEmailLocale"] = _serialize_subscription_invoice_email_locale(invoice_email_locale)
        query = []
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/subscriptions/pre-register",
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
                error = _deserialize_subscription_already_exists_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionAlreadyExistsError(error)
            try:
                error = _deserialize_subscription_currency_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCurrencyMismatchError(error)
            try:
                error = _deserialize_subscription_customer_email_required_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerEmailRequiredError(error)
            try:
                error = _deserialize_subscription_discount_already_applied_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountAlreadyAppliedError(error)
            try:
                error = _deserialize_subscription_discount_archived_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountArchivedError(error)
            try:
                error = _deserialize_subscription_discount_currency_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountCurrencyMismatchError(error)
            try:
                error = _deserialize_subscription_discount_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountNotFoundError(error)
            try:
                error = _deserialize_subscription_discount_products_not_in_subscription_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountProductsNotInSubscriptionError(error)
            try:
                error = _deserialize_subscription_discount_redeem_by_passed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountRedeemByPassedError(error)
            try:
                error = _deserialize_subscription_interval_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionIntervalMismatchError(error)
            try:
                error = _deserialize_subscription_product_archived_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductArchivedError(error)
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
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_pre_register_subscription_response(response.json())
    async def pre_register_subscription_async(
        self,
        *,
        id: Optional[str] = None,
        customer: SubscriptionPreRegisterCustomerInput,
        items: list[SubscriptionItem],
        discounts: Optional[list[SubscriptionDiscountApplication]] = None,
        end_date: Optional[str] = None,
        send_invoice_email: Optional[bool] = None,
        metadata: Optional[Map_String] = None,
        payment_options: Optional[SubscriptionPaymentOptions] = None,
        memo: Optional[str] = None,
        invoice_email_locale: Optional[SubscriptionInvoiceEmailLocale] = None,
    ) -> PreRegisterSubscriptionResponse:
        """구독 사전 등록

        결제수단 없이 구독을 미리 만듭니다. 구독 등록 SDK로 결제수단이 등록되면 그 시점에 구독이 시작되고 첫 회차를 결제합니다. 그 전까지 구독은 INCOMPLETE 상태이며 시작일이 없습니다. 고객이 없으면 함께 만들고, 있으면 입력한 필드만 갱신합니다.

        Args:
            id (str, optional):
                구독 아이디

                미입력 시 자동 생성됩니다.
            customer (SubscriptionPreRegisterCustomerInput):
                구독 고객
            items (list[SubscriptionItem]):
                구독 항목

                정기 과금 상품이 하나 이상 있어야 합니다.
            discounts (list[SubscriptionDiscountApplication], optional):
                붙일 할인

                할인마다 적용 범위와 지속 방식을 정합니다.
            end_date (str, optional):
                구독 종료일

                구독이 끝나는 날로, 오늘보다 뒤여야 합니다. 이날이 되면 구독 등록을 할 수 없습니다. 미입력 시 무기한입니다.
                (yyyy-MM-dd)
            send_invoice_email (bool, optional):
                인보이스 메일 발송 여부

                미입력 시 고객 이메일이 있으면 발송합니다.
            metadata (Map_String, optional):
                사용자 정의 데이터
            payment_options (SubscriptionPaymentOptions, optional):
                결제 옵션

                매 회차 결제 요청에 그대로 실립니다. 미입력 시 모두 비어 있습니다.
            memo (str, optional):
                메모

                고객사 내부 메모입니다.
            invoice_email_locale (SubscriptionInvoiceEmailLocale, optional):
                인보이스 메일 언어

                결제 결과 메일을 보낼 언어입니다. 미입력 시 한국어로 보냅니다. 결제 옵션의 언어와는 무관합니다.


        Raises:
            PreRegisterSubscriptionError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if id is not None:
            request_body["id"] = id
        request_body["customer"] = _serialize_subscription_pre_register_customer_input(customer)
        request_body["items"] = [_serialize_subscription_item(item) for item in items]
        if discounts is not None:
            request_body["discounts"] = [_serialize_subscription_discount_application(item) for item in discounts]
        if end_date is not None:
            request_body["endDate"] = end_date
        if send_invoice_email is not None:
            request_body["sendInvoiceEmail"] = send_invoice_email
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if payment_options is not None:
            request_body["paymentOptions"] = _serialize_subscription_payment_options(payment_options)
        if memo is not None:
            request_body["memo"] = memo
        if invoice_email_locale is not None:
            request_body["invoiceEmailLocale"] = _serialize_subscription_invoice_email_locale(invoice_email_locale)
        query = []
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/subscriptions/pre-register",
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
                error = _deserialize_subscription_already_exists_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionAlreadyExistsError(error)
            try:
                error = _deserialize_subscription_currency_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCurrencyMismatchError(error)
            try:
                error = _deserialize_subscription_customer_email_required_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerEmailRequiredError(error)
            try:
                error = _deserialize_subscription_discount_already_applied_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountAlreadyAppliedError(error)
            try:
                error = _deserialize_subscription_discount_archived_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountArchivedError(error)
            try:
                error = _deserialize_subscription_discount_currency_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountCurrencyMismatchError(error)
            try:
                error = _deserialize_subscription_discount_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountNotFoundError(error)
            try:
                error = _deserialize_subscription_discount_products_not_in_subscription_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountProductsNotInSubscriptionError(error)
            try:
                error = _deserialize_subscription_discount_redeem_by_passed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountRedeemByPassedError(error)
            try:
                error = _deserialize_subscription_interval_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionIntervalMismatchError(error)
            try:
                error = _deserialize_subscription_product_archived_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductArchivedError(error)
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
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_pre_register_subscription_response(response.json())
    def get_subscription(
        self,
        *,
        subscription_id: str,
    ) -> GetSubscriptionResponse:
        """구독 조회

        주어진 아이디로 구독을 조회합니다. 붙어 있는 할인과 다음 청구 예정 시각이 함께 내려갑니다.

        Args:
            subscription_id (str):
                구독 아이디


        Raises:
            GetSubscriptionError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}",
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
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_response(response.json())
    async def get_subscription_async(
        self,
        *,
        subscription_id: str,
    ) -> GetSubscriptionResponse:
        """구독 조회

        주어진 아이디로 구독을 조회합니다. 붙어 있는 할인과 다음 청구 예정 시각이 함께 내려갑니다.

        Args:
            subscription_id (str):
                구독 아이디


        Raises:
            GetSubscriptionError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}",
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
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_response(response.json())
    def update_subscription(
        self,
        *,
        subscription_id: str,
        items: Optional[list[SubscriptionItem]] = None,
        end_date: Optional[str] = None,
        send_invoice_email: Optional[bool] = None,
        next_billing_date: Optional[str] = None,
        metadata: Optional[Map_String] = None,
        payment_options: Optional[UpdateSubscriptionBodyPaymentOptions] = None,
        memo: Optional[str] = None,
        invoice_email_locale: Optional[SubscriptionInvoiceEmailLocale] = None,
    ) -> UpdateSubscriptionResponse:
        """구독 수정

        구독을 수정합니다. 입력하지 않은 필드는 기존 값을 유지하며, 변경은 다음 결제부터 반영됩니다. 일할 계산은 하지 않습니다.

        Args:
            subscription_id (str):
                구독 아이디
            items (list[SubscriptionItem], optional):
                구독 항목

                전체 교체입니다. 추가·삭제·수량 변경을 한 번에 보냅니다. 정기 과금 상품이 하나 이상 있어야 하고, 담긴 정기 상품들의 청구 주기와 담긴 상품들의 통화가 같아야 합니다. 시작한 구독은 청구 주기나 통화가 다른 상품으로 바꿀 수 없고, 사전 등록 상태(구독 등록 전)에서는 새 상품의 청구 주기와 통화를 따릅니다. 통화가 바뀔 때 통화가 다른 정액 할인이 붙어 있으면 바꿀 수 없으니 할인을 먼저 떼어야 합니다. 일회성 상품은 첫 회차에만 청구되므로, 첫 회차를 청구한 뒤에는 일회성 상품을 새로 담을 수 없습니다.
            end_date (str, optional):
                구독 종료일

                구독이 끝나는 날로, 오늘보다 뒤여야 합니다. 이날과 그 뒤로는 청구하지 않습니다. null을 보내면 무기한이 됩니다.
                (yyyy-MM-dd)
            send_invoice_email (bool, optional):
                인보이스 메일 발송 여부

                null을 보내도 무시됩니다.
            next_billing_date (str, optional):
                다음 청구일

                정기결제일을 옮깁니다. 오늘보다 뒤이고 종료일보다 앞이어야 하며, 지정한 날짜가 새 청구 기준일이 됩니다. 기준 시각과 회차 번호는 유지됩니다. 사전 등록한 구독은 구독 등록 전에 지정할 수 없습니다. null을 보내도 무시됩니다.
                (yyyy-MM-dd)
            metadata (Map_String, optional):
                사용자 정의 데이터

                입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
            payment_options (UpdateSubscriptionBodyPaymentOptions, optional):
                결제 옵션

                입력한 필드만 고치고, null을 보낸 필드는 지웁니다. 다음 결제와 실패한 인보이스의 재시도부터 반영됩니다. 고객에게 등록된 결제수단이 있으면 고친 값으로 결제할 수 있는지 미리 확인하고, 결제할 수 없으면 수정하지 않습니다. 결제 옵션 자체에 null을 보내면 무시됩니다.
            memo (str, optional):
                메모

                고객사 내부 메모입니다. null을 보내면 지웁니다.
            invoice_email_locale (SubscriptionInvoiceEmailLocale, optional):
                인보이스 메일 언어

                다음에 보내는 결제 결과 메일부터 반영됩니다. null을 보내면 지우고, 이후 메일은 한국어로 보냅니다.


        Raises:
            UpdateSubscriptionError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if items is not None:
            request_body["items"] = [_serialize_subscription_item(item) for item in items]
        if end_date is not None:
            request_body["endDate"] = end_date
        if send_invoice_email is not None:
            request_body["sendInvoiceEmail"] = send_invoice_email
        if next_billing_date is not None:
            request_body["nextBillingDate"] = next_billing_date
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if payment_options is not None:
            request_body["paymentOptions"] = _serialize_update_subscription_body_payment_options(payment_options)
        if memo is not None:
            request_body["memo"] = memo
        if invoice_email_locale is not None:
            request_body["invoiceEmailLocale"] = _serialize_subscription_invoice_email_locale(invoice_email_locale)
        query = []
        response = self._sync_client.request(
            "PATCH",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}",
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
                error = _deserialize_subscription_currency_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCurrencyMismatchError(error)
            try:
                error = _deserialize_subscription_customer_email_required_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerEmailRequiredError(error)
            try:
                error = _deserialize_subscription_interval_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionIntervalMismatchError(error)
            try:
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
            try:
                error = _deserialize_subscription_one_time_product_not_addable_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionOneTimeProductNotAddableError(error)
            try:
                error = _deserialize_subscription_product_archived_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductArchivedError(error)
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
        return _deserialize_update_subscription_response(response.json())
    async def update_subscription_async(
        self,
        *,
        subscription_id: str,
        items: Optional[list[SubscriptionItem]] = None,
        end_date: Optional[str] = None,
        send_invoice_email: Optional[bool] = None,
        next_billing_date: Optional[str] = None,
        metadata: Optional[Map_String] = None,
        payment_options: Optional[UpdateSubscriptionBodyPaymentOptions] = None,
        memo: Optional[str] = None,
        invoice_email_locale: Optional[SubscriptionInvoiceEmailLocale] = None,
    ) -> UpdateSubscriptionResponse:
        """구독 수정

        구독을 수정합니다. 입력하지 않은 필드는 기존 값을 유지하며, 변경은 다음 결제부터 반영됩니다. 일할 계산은 하지 않습니다.

        Args:
            subscription_id (str):
                구독 아이디
            items (list[SubscriptionItem], optional):
                구독 항목

                전체 교체입니다. 추가·삭제·수량 변경을 한 번에 보냅니다. 정기 과금 상품이 하나 이상 있어야 하고, 담긴 정기 상품들의 청구 주기와 담긴 상품들의 통화가 같아야 합니다. 시작한 구독은 청구 주기나 통화가 다른 상품으로 바꿀 수 없고, 사전 등록 상태(구독 등록 전)에서는 새 상품의 청구 주기와 통화를 따릅니다. 통화가 바뀔 때 통화가 다른 정액 할인이 붙어 있으면 바꿀 수 없으니 할인을 먼저 떼어야 합니다. 일회성 상품은 첫 회차에만 청구되므로, 첫 회차를 청구한 뒤에는 일회성 상품을 새로 담을 수 없습니다.
            end_date (str, optional):
                구독 종료일

                구독이 끝나는 날로, 오늘보다 뒤여야 합니다. 이날과 그 뒤로는 청구하지 않습니다. null을 보내면 무기한이 됩니다.
                (yyyy-MM-dd)
            send_invoice_email (bool, optional):
                인보이스 메일 발송 여부

                null을 보내도 무시됩니다.
            next_billing_date (str, optional):
                다음 청구일

                정기결제일을 옮깁니다. 오늘보다 뒤이고 종료일보다 앞이어야 하며, 지정한 날짜가 새 청구 기준일이 됩니다. 기준 시각과 회차 번호는 유지됩니다. 사전 등록한 구독은 구독 등록 전에 지정할 수 없습니다. null을 보내도 무시됩니다.
                (yyyy-MM-dd)
            metadata (Map_String, optional):
                사용자 정의 데이터

                입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
            payment_options (UpdateSubscriptionBodyPaymentOptions, optional):
                결제 옵션

                입력한 필드만 고치고, null을 보낸 필드는 지웁니다. 다음 결제와 실패한 인보이스의 재시도부터 반영됩니다. 고객에게 등록된 결제수단이 있으면 고친 값으로 결제할 수 있는지 미리 확인하고, 결제할 수 없으면 수정하지 않습니다. 결제 옵션 자체에 null을 보내면 무시됩니다.
            memo (str, optional):
                메모

                고객사 내부 메모입니다. null을 보내면 지웁니다.
            invoice_email_locale (SubscriptionInvoiceEmailLocale, optional):
                인보이스 메일 언어

                다음에 보내는 결제 결과 메일부터 반영됩니다. null을 보내면 지우고, 이후 메일은 한국어로 보냅니다.


        Raises:
            UpdateSubscriptionError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if items is not None:
            request_body["items"] = [_serialize_subscription_item(item) for item in items]
        if end_date is not None:
            request_body["endDate"] = end_date
        if send_invoice_email is not None:
            request_body["sendInvoiceEmail"] = send_invoice_email
        if next_billing_date is not None:
            request_body["nextBillingDate"] = next_billing_date
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if payment_options is not None:
            request_body["paymentOptions"] = _serialize_update_subscription_body_payment_options(payment_options)
        if memo is not None:
            request_body["memo"] = memo
        if invoice_email_locale is not None:
            request_body["invoiceEmailLocale"] = _serialize_subscription_invoice_email_locale(invoice_email_locale)
        query = []
        response = await self._async_client.request(
            "PATCH",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}",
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
                error = _deserialize_subscription_currency_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCurrencyMismatchError(error)
            try:
                error = _deserialize_subscription_customer_email_required_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerEmailRequiredError(error)
            try:
                error = _deserialize_subscription_interval_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionIntervalMismatchError(error)
            try:
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
            try:
                error = _deserialize_subscription_one_time_product_not_addable_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionOneTimeProductNotAddableError(error)
            try:
                error = _deserialize_subscription_product_archived_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionProductArchivedError(error)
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
        return _deserialize_update_subscription_response(response.json())
    def cancel_subscription(
        self,
        *,
        subscription_id: str,
    ) -> CancelSubscriptionResponse:
        """구독 해지

        구독을 해지합니다. 해지한 구독은 다시 살릴 수 없습니다.

        Args:
            subscription_id (str):
                구독 아이디


        Raises:
            CancelSubscriptionError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/cancel",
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
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_cancel_subscription_response(response.json())
    async def cancel_subscription_async(
        self,
        *,
        subscription_id: str,
    ) -> CancelSubscriptionResponse:
        """구독 해지

        구독을 해지합니다. 해지한 구독은 다시 살릴 수 없습니다.

        Args:
            subscription_id (str):
                구독 아이디


        Raises:
            CancelSubscriptionError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/cancel",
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
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_cancel_subscription_response(response.json())
    def charge_test_subscription(
        self,
        *,
        subscription_id: str,
        simulate_failure: Optional[bool] = None,
    ) -> ChargeTestSubscriptionResponse:
        """테스트 구독 즉시 청구

        테스트 고객의 구독을 지금 한 회차 청구합니다. 다음 청구 예정 회차를 앞당겨 청구하며, 결제 실패를 시험하려면 실패 시뮬레이션을 켭니다.

        Args:
            subscription_id (str):
                구독 아이디
            simulate_failure (bool, optional):
                실패 시뮬레이션 여부

                true면 결제사에 요청하지 않고 결제 실패로 처리합니다. 실패 웹훅과 미완료 상태를 시험할 때 씁니다.


        Raises:
            ChargeTestSubscriptionError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if simulate_failure is not None:
            request_body["simulateFailure"] = simulate_failure
        query = []
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/charge-test",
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
                error = _deserialize_subscription_customer_not_in_test_mode_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerNotInTestModeError(error)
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
        return _deserialize_charge_test_subscription_response(response.json())
    async def charge_test_subscription_async(
        self,
        *,
        subscription_id: str,
        simulate_failure: Optional[bool] = None,
    ) -> ChargeTestSubscriptionResponse:
        """테스트 구독 즉시 청구

        테스트 고객의 구독을 지금 한 회차 청구합니다. 다음 청구 예정 회차를 앞당겨 청구하며, 결제 실패를 시험하려면 실패 시뮬레이션을 켭니다.

        Args:
            subscription_id (str):
                구독 아이디
            simulate_failure (bool, optional):
                실패 시뮬레이션 여부

                true면 결제사에 요청하지 않고 결제 실패로 처리합니다. 실패 웹훅과 미완료 상태를 시험할 때 씁니다.


        Raises:
            ChargeTestSubscriptionError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if simulate_failure is not None:
            request_body["simulateFailure"] = simulate_failure
        query = []
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/charge-test",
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
                error = _deserialize_subscription_customer_not_in_test_mode_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerNotInTestModeError(error)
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
        return _deserialize_charge_test_subscription_response(response.json())
    def get_subscription_discount_usages(
        self,
        *,
        subscription_id: str,
    ) -> GetSubscriptionDiscountUsagesResponse:
        """구독에 붙은 할인 조회

        구독에 붙어 있는 할인을 남은 회차와 상태와 함께 조회합니다. 제거된 할인은 빠집니다.

        Args:
            subscription_id (str):
                구독 아이디


        Raises:
            GetSubscriptionDiscountUsagesError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/discounts",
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
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_discount_usages_response(response.json())
    async def get_subscription_discount_usages_async(
        self,
        *,
        subscription_id: str,
    ) -> GetSubscriptionDiscountUsagesResponse:
        """구독에 붙은 할인 조회

        구독에 붙어 있는 할인을 남은 회차와 상태와 함께 조회합니다. 제거된 할인은 빠집니다.

        Args:
            subscription_id (str):
                구독 아이디


        Raises:
            GetSubscriptionDiscountUsagesError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/discounts",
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
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_discount_usages_response(response.json())
    def add_subscription_discount(
        self,
        *,
        subscription_id: str,
        discount_id: str,
        applies_to: SubscriptionDiscountAppliesTo,
        duration: SubscriptionDiscountDuration,
    ) -> AddSubscriptionDiscountResponse:
        """구독에 할인 추가

        구독에 할인을 붙입니다. 다음 결제부터 적용되며 결제 직전까지 추가할 수 있습니다. 개수 제한은 없고 같은 할인을 중복해서 붙일 수는 없습니다.

        Args:
            subscription_id (str):
                구독 아이디
            discount_id (str):
                붙일 할인 아이디
            applies_to (SubscriptionDiscountAppliesTo):
                적용 범위

                같은 할인을 상품 범위로 여러 번 붙일 수 있으나 상품이 겹치면 안 되고, 구독 전체 범위는 하나만 둘 수 있습니다.
            duration (SubscriptionDiscountDuration):
                지속 방식


        Raises:
            AddSubscriptionDiscountError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["discountId"] = discount_id
        request_body["appliesTo"] = _serialize_subscription_discount_applies_to(applies_to)
        request_body["duration"] = _serialize_subscription_discount_duration(duration)
        query = []
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/discounts",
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
                error = _deserialize_subscription_discount_already_applied_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountAlreadyAppliedError(error)
            try:
                error = _deserialize_subscription_discount_archived_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountArchivedError(error)
            try:
                error = _deserialize_subscription_discount_currency_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountCurrencyMismatchError(error)
            try:
                error = _deserialize_subscription_discount_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountNotFoundError(error)
            try:
                error = _deserialize_subscription_discount_products_not_in_subscription_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountProductsNotInSubscriptionError(error)
            try:
                error = _deserialize_subscription_discount_redeem_by_passed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountRedeemByPassedError(error)
            try:
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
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
        return _deserialize_add_subscription_discount_response(response.json())
    async def add_subscription_discount_async(
        self,
        *,
        subscription_id: str,
        discount_id: str,
        applies_to: SubscriptionDiscountAppliesTo,
        duration: SubscriptionDiscountDuration,
    ) -> AddSubscriptionDiscountResponse:
        """구독에 할인 추가

        구독에 할인을 붙입니다. 다음 결제부터 적용되며 결제 직전까지 추가할 수 있습니다. 개수 제한은 없고 같은 할인을 중복해서 붙일 수는 없습니다.

        Args:
            subscription_id (str):
                구독 아이디
            discount_id (str):
                붙일 할인 아이디
            applies_to (SubscriptionDiscountAppliesTo):
                적용 범위

                같은 할인을 상품 범위로 여러 번 붙일 수 있으나 상품이 겹치면 안 되고, 구독 전체 범위는 하나만 둘 수 있습니다.
            duration (SubscriptionDiscountDuration):
                지속 방식


        Raises:
            AddSubscriptionDiscountError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["discountId"] = discount_id
        request_body["appliesTo"] = _serialize_subscription_discount_applies_to(applies_to)
        request_body["duration"] = _serialize_subscription_discount_duration(duration)
        query = []
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/discounts",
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
                error = _deserialize_subscription_discount_already_applied_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountAlreadyAppliedError(error)
            try:
                error = _deserialize_subscription_discount_archived_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountArchivedError(error)
            try:
                error = _deserialize_subscription_discount_currency_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountCurrencyMismatchError(error)
            try:
                error = _deserialize_subscription_discount_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountNotFoundError(error)
            try:
                error = _deserialize_subscription_discount_products_not_in_subscription_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountProductsNotInSubscriptionError(error)
            try:
                error = _deserialize_subscription_discount_redeem_by_passed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountRedeemByPassedError(error)
            try:
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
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
        return _deserialize_add_subscription_discount_response(response.json())
    def remove_subscription_discount(
        self,
        *,
        subscription_id: str,
        discount_id: str,
        applies_to: Optional[SubscriptionDiscountAppliesTo] = None,
    ) -> RemoveSubscriptionDiscountResponse:
        """구독에서 할인 제거

        구독에서 할인을 제거합니다. 적용 범위를 지정하면 그 범위로 붙은 것만, 지정하지 않으면 그 할인이 붙은 모든 범위를 제거합니다. 다음 결제부터 그 할인이 적용되지 않습니다. 붙어 있지 않으면 아무 일도 하지 않습니다.

        Args:
            subscription_id (str):
                구독 아이디
            discount_id (str):
                제거할 할인 아이디
            applies_to (SubscriptionDiscountAppliesTo, optional):
                제거할 적용 범위

                미입력 시 그 할인이 붙은 모든 범위를 제거합니다.


        Raises:
            RemoveSubscriptionDiscountError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if applies_to is not None:
            request_body["appliesTo"] = _serialize_subscription_discount_applies_to(applies_to)
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        query.append(("requestBody", json.dumps(request_body)))
        response = self._sync_client.request(
            "DELETE",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/discounts/{encode_path_parameter(discount_id)}",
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
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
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
        return _deserialize_remove_subscription_discount_response(response.json())
    async def remove_subscription_discount_async(
        self,
        *,
        subscription_id: str,
        discount_id: str,
        applies_to: Optional[SubscriptionDiscountAppliesTo] = None,
    ) -> RemoveSubscriptionDiscountResponse:
        """구독에서 할인 제거

        구독에서 할인을 제거합니다. 적용 범위를 지정하면 그 범위로 붙은 것만, 지정하지 않으면 그 할인이 붙은 모든 범위를 제거합니다. 다음 결제부터 그 할인이 적용되지 않습니다. 붙어 있지 않으면 아무 일도 하지 않습니다.

        Args:
            subscription_id (str):
                구독 아이디
            discount_id (str):
                제거할 할인 아이디
            applies_to (SubscriptionDiscountAppliesTo, optional):
                제거할 적용 범위

                미입력 시 그 할인이 붙은 모든 범위를 제거합니다.


        Raises:
            RemoveSubscriptionDiscountError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if applies_to is not None:
            request_body["appliesTo"] = _serialize_subscription_discount_applies_to(applies_to)
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        query.append(("requestBody", json.dumps(request_body)))
        response = await self._async_client.request(
            "DELETE",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/discounts/{encode_path_parameter(discount_id)}",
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
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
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
        return _deserialize_remove_subscription_discount_response(response.json())
    def preview_subscription_invoice(
        self,
        *,
        subscription_id: str,
    ) -> PreviewSubscriptionInvoiceResponse:
        """다음 인보이스 미리보기

        구독의 다음 회차가 어떻게 청구될지 미리 계산해 보여줍니다. 실제 인보이스를 만들지는 않습니다.

        Args:
            subscription_id (str):
                구독 아이디


        Raises:
            PreviewSubscriptionInvoiceError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/invoice-preview",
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
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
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
        return _deserialize_preview_subscription_invoice_response(response.json())
    async def preview_subscription_invoice_async(
        self,
        *,
        subscription_id: str,
    ) -> PreviewSubscriptionInvoiceResponse:
        """다음 인보이스 미리보기

        구독의 다음 회차가 어떻게 청구될지 미리 계산해 보여줍니다. 실제 인보이스를 만들지는 않습니다.

        Args:
            subscription_id (str):
                구독 아이디


        Raises:
            PreviewSubscriptionInvoiceError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/invoice-preview",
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
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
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
        return _deserialize_preview_subscription_invoice_response(response.json())
    def get_subscription_invoices(
        self,
        *,
        subscription_id: str,
        page: PageInput,
        from_: Optional[str] = None,
        to: Optional[str] = None,
    ) -> GetSubscriptionInvoicesResponse:
        """구독의 인보이스 다건 조회

        한 구독의 인보이스를 청구 일시 역순으로 조회합니다.

        Args:
            subscription_id (str):
                구독 아이디
            page (PageInput):
                페이지 정보
            from_ (str, optional):
                조회 시작 일시

                청구 일시 기준입니다. 미입력 시 90일 전입니다.
                (RFC 3339 date-time)
            to (str, optional):
                조회 종료 일시

                청구 일시 기준입니다. 미입력 시 현재입니다.
                (RFC 3339 date-time)


        Raises:
            GetSubscriptionInvoicesError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["page"] = _serialize_page_input(page)
        if from_ is not None:
            request_body["from"] = from_
        if to is not None:
            request_body["to"] = to
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/invoices",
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
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_invoices_response(response.json())
    async def get_subscription_invoices_async(
        self,
        *,
        subscription_id: str,
        page: PageInput,
        from_: Optional[str] = None,
        to: Optional[str] = None,
    ) -> GetSubscriptionInvoicesResponse:
        """구독의 인보이스 다건 조회

        한 구독의 인보이스를 청구 일시 역순으로 조회합니다.

        Args:
            subscription_id (str):
                구독 아이디
            page (PageInput):
                페이지 정보
            from_ (str, optional):
                조회 시작 일시

                청구 일시 기준입니다. 미입력 시 90일 전입니다.
                (RFC 3339 date-time)
            to (str, optional):
                조회 종료 일시

                청구 일시 기준입니다. 미입력 시 현재입니다.
                (RFC 3339 date-time)


        Raises:
            GetSubscriptionInvoicesError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["page"] = _serialize_page_input(page)
        if from_ is not None:
            request_body["from"] = from_
        if to is not None:
            request_body["to"] = to
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/invoices",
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
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_invoices_response(response.json())
    def pause_subscription(
        self,
        *,
        subscription_id: str,
    ) -> PauseSubscriptionResponse:
        """구독 일시중지

        구독을 일시중지합니다. 중지 중에는 인보이스 생성과 결제가 없습니다.

        Args:
            subscription_id (str):
                구독 아이디


        Raises:
            PauseSubscriptionError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/pause",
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
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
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
        return _deserialize_pause_subscription_response(response.json())
    async def pause_subscription_async(
        self,
        *,
        subscription_id: str,
    ) -> PauseSubscriptionResponse:
        """구독 일시중지

        구독을 일시중지합니다. 중지 중에는 인보이스 생성과 결제가 없습니다.

        Args:
            subscription_id (str):
                구독 아이디


        Raises:
            PauseSubscriptionError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/pause",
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
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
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
        return _deserialize_pause_subscription_response(response.json())
    def resume_subscription(
        self,
        *,
        subscription_id: str,
    ) -> ResumeSubscriptionResponse:
        """구독 재개

        일시중지한 구독을 재개합니다. 청구 기준일과 기준 시각을 유지하므로 원래 정기결제일에 다음 인보이스를 만듭니다.

        Args:
            subscription_id (str):
                구독 아이디


        Raises:
            ResumeSubscriptionError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/resume",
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
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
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
        return _deserialize_resume_subscription_response(response.json())
    async def resume_subscription_async(
        self,
        *,
        subscription_id: str,
    ) -> ResumeSubscriptionResponse:
        """구독 재개

        일시중지한 구독을 재개합니다. 청구 기준일과 기준 시각을 유지하므로 원래 정기결제일에 다음 인보이스를 만듭니다.

        Args:
            subscription_id (str):
                구독 아이디


        Raises:
            ResumeSubscriptionError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/subscriptions/{encode_path_parameter(subscription_id)}/resume",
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
                error = _deserialize_subscription_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionNotFoundError(error)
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
        return _deserialize_resume_subscription_response(response.json())
