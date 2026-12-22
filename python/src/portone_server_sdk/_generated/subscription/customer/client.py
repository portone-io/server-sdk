from __future__ import annotations
import httpx
import json
from httpx import AsyncClient, Client as SyncClient
from ...._user_agent import USER_AGENT
from typing import Optional
from ...errors import ForbiddenError, InvalidRequestError, SubscriptionAlreadyExistsError, SubscriptionBillingKeyAlreadyRegisteredError, SubscriptionBillingKeyHasSchedulesError, SubscriptionBillingKeyModeMismatchError, SubscriptionBillingKeyNotFoundError, SubscriptionBillingKeyRevokeFailedError, SubscriptionCurrencyMismatchError, SubscriptionCustomerAlreadyExistsError, SubscriptionCustomerEmailRequiredError, SubscriptionCustomerHasNoBillingKeyError, SubscriptionCustomerNotFoundError, SubscriptionDiscountAlreadyAppliedError, SubscriptionDiscountArchivedError, SubscriptionDiscountCurrencyMismatchError, SubscriptionDiscountNotFoundError, SubscriptionDiscountProductsNotInSubscriptionError, SubscriptionDiscountRedeemByPassedError, SubscriptionIntervalMismatchError, SubscriptionProductArchivedError, SubscriptionProductBillingPausedError, SubscriptionProductNotFoundError, UnauthorizedError, UnknownError
from ...common.forbidden_error import _deserialize_forbidden_error
from ...common.invalid_request_error import _deserialize_invalid_request_error
from ...common.subscription_already_exists_error import _deserialize_subscription_already_exists_error
from ...subscription.customer.subscription_billing_key_already_registered_error import _deserialize_subscription_billing_key_already_registered_error
from ...subscription.customer.subscription_billing_key_has_schedules_error import _deserialize_subscription_billing_key_has_schedules_error
from ...subscription.customer.subscription_billing_key_mode_mismatch_error import _deserialize_subscription_billing_key_mode_mismatch_error
from ...subscription.customer.subscription_billing_key_not_found_error import _deserialize_subscription_billing_key_not_found_error
from ...subscription.customer.subscription_billing_key_revoke_failed_error import _deserialize_subscription_billing_key_revoke_failed_error
from ...common.subscription_currency_mismatch_error import _deserialize_subscription_currency_mismatch_error
from ...subscription.customer.subscription_customer_already_exists_error import _deserialize_subscription_customer_already_exists_error
from ...common.subscription_customer_email_required_error import _deserialize_subscription_customer_email_required_error
from ...common.subscription_customer_has_no_billing_key_error import _deserialize_subscription_customer_has_no_billing_key_error
from ...common.subscription_customer_not_found_error import _deserialize_subscription_customer_not_found_error
from ...common.subscription_discount_already_applied_error import _deserialize_subscription_discount_already_applied_error
from ...common.subscription_discount_archived_error import _deserialize_subscription_discount_archived_error
from ...common.subscription_discount_currency_mismatch_error import _deserialize_subscription_discount_currency_mismatch_error
from ...common.subscription_discount_not_found_error import _deserialize_subscription_discount_not_found_error
from ...common.subscription_discount_products_not_in_subscription_error import _deserialize_subscription_discount_products_not_in_subscription_error
from ...common.subscription_discount_redeem_by_passed_error import _deserialize_subscription_discount_redeem_by_passed_error
from ...common.subscription_interval_mismatch_error import _deserialize_subscription_interval_mismatch_error
from ...common.subscription_product_archived_error import _deserialize_subscription_product_archived_error
from ...common.subscription_product_billing_paused_error import _deserialize_subscription_product_billing_paused_error
from ...common.subscription_product_not_found_error import _deserialize_subscription_product_not_found_error
from ...common.unauthorized_error import _deserialize_unauthorized_error
from ...subscription.customer.create_subscription_customer_response import CreateSubscriptionCustomerResponse, _deserialize_create_subscription_customer_response, _serialize_create_subscription_customer_response
from ...subscription.customer.delete_subscription_customers_response import DeleteSubscriptionCustomersResponse, _deserialize_delete_subscription_customers_response, _serialize_delete_subscription_customers_response
from ...subscription.customer.get_subscription_customer_invoices_response import GetSubscriptionCustomerInvoicesResponse, _deserialize_get_subscription_customer_invoices_response, _serialize_get_subscription_customer_invoices_response
from ...subscription.customer.get_subscription_customer_response import GetSubscriptionCustomerResponse, _deserialize_get_subscription_customer_response, _serialize_get_subscription_customer_response
from ...subscription.customer.get_subscription_customer_subscriptions_response import GetSubscriptionCustomerSubscriptionsResponse, _deserialize_get_subscription_customer_subscriptions_response, _serialize_get_subscription_customer_subscriptions_response
from ...subscription.customer.get_subscription_customers_response import GetSubscriptionCustomersResponse, _deserialize_get_subscription_customers_response, _serialize_get_subscription_customers_response
from ...common.map_string import Map_String, _deserialize_map_string, _serialize_map_string
from ...subscription.customer.mark_subscription_customers_dormant_response import MarkSubscriptionCustomersDormantResponse, _deserialize_mark_subscription_customers_dormant_response, _serialize_mark_subscription_customers_dormant_response
from ...common.page_input import PageInput, _deserialize_page_input, _serialize_page_input
from ...subscription.customer.resume_subscription_customers_response import ResumeSubscriptionCustomersResponse, _deserialize_resume_subscription_customers_response, _serialize_resume_subscription_customers_response
from ...subscription.customer.revoke_subscription_customer_payment_method_response import RevokeSubscriptionCustomerPaymentMethodResponse, _deserialize_revoke_subscription_customer_payment_method_response, _serialize_revoke_subscription_customer_payment_method_response
from ...subscription.customer.subscription_customer_create_subscription_input import SubscriptionCustomerCreateSubscriptionInput, _deserialize_subscription_customer_create_subscription_input, _serialize_subscription_customer_create_subscription_input
from ...subscription.customer.subscription_customer_delete_reason import SubscriptionCustomerDeleteReason, _deserialize_subscription_customer_delete_reason, _serialize_subscription_customer_delete_reason
from ...subscription.customer.subscription_customer_filter_input import SubscriptionCustomerFilterInput, _deserialize_subscription_customer_filter_input, _serialize_subscription_customer_filter_input
from ...common.subscription_status import SubscriptionStatus, _deserialize_subscription_status, _serialize_subscription_status
from ...subscription.customer.update_subscription_customer_response import UpdateSubscriptionCustomerResponse, _deserialize_update_subscription_customer_response, _serialize_update_subscription_customer_response
from ...._api_path import encode_path_parameter
class CustomerClient:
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
    def get_subscription_customers(
        self,
        *,
        page: PageInput,
        metadata: Optional[Map_String] = None,
        filter: Optional[SubscriptionCustomerFilterInput] = None,
    ) -> GetSubscriptionCustomersResponse:
        """구독 고객 다건 조회

        조건에 맞는 구독 고객 리스트를 생성 시각 역순으로 조회합니다. 삭제된 고객은 조회되지 않습니다. 결제 구분별 고객 수를 함께 반환합니다.

        Args:
            page (PageInput):
                페이지 정보
            metadata (Map_String, optional):
                사용자 정의 데이터

                입력한 key-value가 모두 일치하는 고객만 조회합니다.
            filter (SubscriptionCustomerFilterInput, optional):
                조회 조건


        Raises:
            GetSubscriptionCustomersError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["page"] = _serialize_page_input(page)
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if filter is not None:
            request_body["filter"] = _serialize_subscription_customer_filter_input(filter)
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/customers",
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
        return _deserialize_get_subscription_customers_response(response.json())
    async def get_subscription_customers_async(
        self,
        *,
        page: PageInput,
        metadata: Optional[Map_String] = None,
        filter: Optional[SubscriptionCustomerFilterInput] = None,
    ) -> GetSubscriptionCustomersResponse:
        """구독 고객 다건 조회

        조건에 맞는 구독 고객 리스트를 생성 시각 역순으로 조회합니다. 삭제된 고객은 조회되지 않습니다. 결제 구분별 고객 수를 함께 반환합니다.

        Args:
            page (PageInput):
                페이지 정보
            metadata (Map_String, optional):
                사용자 정의 데이터

                입력한 key-value가 모두 일치하는 고객만 조회합니다.
            filter (SubscriptionCustomerFilterInput, optional):
                조회 조건


        Raises:
            GetSubscriptionCustomersError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["page"] = _serialize_page_input(page)
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if filter is not None:
            request_body["filter"] = _serialize_subscription_customer_filter_input(filter)
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/customers",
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
        return _deserialize_get_subscription_customers_response(response.json())
    def create_subscription_customer(
        self,
        *,
        id: Optional[str] = None,
        name: Optional[str] = None,
        email: Optional[str] = None,
        phone_number: Optional[str] = None,
        business_registration_number: Optional[str] = None,
        billing_key: Optional[str] = None,
        metadata: Optional[Map_String] = None,
        memo: Optional[str] = None,
        subscription: Optional[SubscriptionCustomerCreateSubscriptionInput] = None,
        create_only: Optional[bool] = None,
    ) -> CreateSubscriptionCustomerResponse:
        """구독 고객 등록

        구독 고객을 등록합니다. 빌링키를 함께 보내면 결제수단까지 등록하고, 보내지 않으면 결제수단 없이 고객만 등록합니다. 이미 있는 고객이면 입력한 필드만 갱신하며, 새 고객만 등록하려면 createOnly를 사용합니다. 이미 빌링키가 있는 고객에 빌링키를 보내면 새 빌링키로 교체하며, 이전 빌링키는 해지하지 않습니다. 삭제된 고객의 아이디로는 다시 등록할 수 없습니다.

        Args:
            id (str, optional):
                고객 아이디

                미입력 시 새 고객으로 등록하고 아이디를 자동 생성합니다. 입력한 아이디의 고객이 있으면 그 고객을 갱신하고, createOnly가 true면 갱신하지 않고 실패합니다.
            name (str, optional):
                고객명

                신규 고객이면 필수입니다.
            email (str, optional):
                이메일
            phone_number (str, optional):
                휴대폰 번호
            business_registration_number (str, optional):
                사업자등록번호
            billing_key (str, optional):
                등록할 빌링키

                해당 상점에서 발급된 카드·페이팔·간편결제 빌링키여야 합니다. 미입력 시 결제수단 없이 고객만 등록하며, 기존 고객이면 빌링키를 바꾸지 않습니다. 구독을 함께 만들려면 필수입니다.
            metadata (Map_String, optional):
                사용자 정의 데이터

                입력한 값으로 전체를 교체합니다.
            memo (str, optional):
                메모

                고객사 내부 메모입니다.
            subscription (SubscriptionCustomerCreateSubscriptionInput, optional):
                함께 만들 구독

                입력하면 고객 등록과 구독 생성을 한 번에 처리합니다. 구독 생성이 실패하면 고객도 만들지 않습니다.
            create_only (bool, optional):
                신규 등록 전용 여부

                true면 새 고객만 등록합니다. 입력한 아이디의 고객이 이미 있으면 갱신하지 않고 실패합니다. 미입력 시 false입니다.


        Raises:
            CreateSubscriptionCustomerError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if id is not None:
            request_body["id"] = id
        if name is not None:
            request_body["name"] = name
        if email is not None:
            request_body["email"] = email
        if phone_number is not None:
            request_body["phoneNumber"] = phone_number
        if business_registration_number is not None:
            request_body["businessRegistrationNumber"] = business_registration_number
        if billing_key is not None:
            request_body["billingKey"] = billing_key
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if memo is not None:
            request_body["memo"] = memo
        if subscription is not None:
            request_body["subscription"] = _serialize_subscription_customer_create_subscription_input(subscription)
        if create_only is not None:
            request_body["createOnly"] = create_only
        query = []
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/customers",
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
                error = _deserialize_subscription_billing_key_already_registered_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionBillingKeyAlreadyRegisteredError(error)
            try:
                error = _deserialize_subscription_billing_key_mode_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionBillingKeyModeMismatchError(error)
            try:
                error = _deserialize_subscription_billing_key_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionBillingKeyNotFoundError(error)
            try:
                error = _deserialize_subscription_currency_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCurrencyMismatchError(error)
            try:
                error = _deserialize_subscription_customer_already_exists_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerAlreadyExistsError(error)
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
        return _deserialize_create_subscription_customer_response(response.json())
    async def create_subscription_customer_async(
        self,
        *,
        id: Optional[str] = None,
        name: Optional[str] = None,
        email: Optional[str] = None,
        phone_number: Optional[str] = None,
        business_registration_number: Optional[str] = None,
        billing_key: Optional[str] = None,
        metadata: Optional[Map_String] = None,
        memo: Optional[str] = None,
        subscription: Optional[SubscriptionCustomerCreateSubscriptionInput] = None,
        create_only: Optional[bool] = None,
    ) -> CreateSubscriptionCustomerResponse:
        """구독 고객 등록

        구독 고객을 등록합니다. 빌링키를 함께 보내면 결제수단까지 등록하고, 보내지 않으면 결제수단 없이 고객만 등록합니다. 이미 있는 고객이면 입력한 필드만 갱신하며, 새 고객만 등록하려면 createOnly를 사용합니다. 이미 빌링키가 있는 고객에 빌링키를 보내면 새 빌링키로 교체하며, 이전 빌링키는 해지하지 않습니다. 삭제된 고객의 아이디로는 다시 등록할 수 없습니다.

        Args:
            id (str, optional):
                고객 아이디

                미입력 시 새 고객으로 등록하고 아이디를 자동 생성합니다. 입력한 아이디의 고객이 있으면 그 고객을 갱신하고, createOnly가 true면 갱신하지 않고 실패합니다.
            name (str, optional):
                고객명

                신규 고객이면 필수입니다.
            email (str, optional):
                이메일
            phone_number (str, optional):
                휴대폰 번호
            business_registration_number (str, optional):
                사업자등록번호
            billing_key (str, optional):
                등록할 빌링키

                해당 상점에서 발급된 카드·페이팔·간편결제 빌링키여야 합니다. 미입력 시 결제수단 없이 고객만 등록하며, 기존 고객이면 빌링키를 바꾸지 않습니다. 구독을 함께 만들려면 필수입니다.
            metadata (Map_String, optional):
                사용자 정의 데이터

                입력한 값으로 전체를 교체합니다.
            memo (str, optional):
                메모

                고객사 내부 메모입니다.
            subscription (SubscriptionCustomerCreateSubscriptionInput, optional):
                함께 만들 구독

                입력하면 고객 등록과 구독 생성을 한 번에 처리합니다. 구독 생성이 실패하면 고객도 만들지 않습니다.
            create_only (bool, optional):
                신규 등록 전용 여부

                true면 새 고객만 등록합니다. 입력한 아이디의 고객이 이미 있으면 갱신하지 않고 실패합니다. 미입력 시 false입니다.


        Raises:
            CreateSubscriptionCustomerError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if id is not None:
            request_body["id"] = id
        if name is not None:
            request_body["name"] = name
        if email is not None:
            request_body["email"] = email
        if phone_number is not None:
            request_body["phoneNumber"] = phone_number
        if business_registration_number is not None:
            request_body["businessRegistrationNumber"] = business_registration_number
        if billing_key is not None:
            request_body["billingKey"] = billing_key
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if memo is not None:
            request_body["memo"] = memo
        if subscription is not None:
            request_body["subscription"] = _serialize_subscription_customer_create_subscription_input(subscription)
        if create_only is not None:
            request_body["createOnly"] = create_only
        query = []
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/customers",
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
                error = _deserialize_subscription_billing_key_already_registered_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionBillingKeyAlreadyRegisteredError(error)
            try:
                error = _deserialize_subscription_billing_key_mode_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionBillingKeyModeMismatchError(error)
            try:
                error = _deserialize_subscription_billing_key_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionBillingKeyNotFoundError(error)
            try:
                error = _deserialize_subscription_currency_mismatch_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCurrencyMismatchError(error)
            try:
                error = _deserialize_subscription_customer_already_exists_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerAlreadyExistsError(error)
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
        return _deserialize_create_subscription_customer_response(response.json())
    def delete_subscription_customers(
        self,
        *,
        customer_ids: list[str],
        reason: SubscriptionCustomerDeleteReason,
        reason_detail: Optional[str] = None,
    ) -> DeleteSubscriptionCustomersResponse:
        """구독 고객 일괄 삭제

        고른 고객을 한 번에 삭제합니다. 최대 100건이며 아이디가 겹치면 안 됩니다. 되돌릴 수 없습니다. 고객의 끝나지 않은 구독을 모두 해지하고, 등록된 빌링키를 해지한 뒤 고객을 삭제하며, 삭제하면서 고객의 개인정보(이름·이메일·휴대폰 번호·사업자등록번호·메모·사용자 정의 데이터·결제수단 정보)를 지웁니다. 인보이스가 하나라도 있는 고객은 삭제하지 않고 구독과 빌링키도 그대로 둡니다. 빌링키 해지가 실패한 고객은 삭제하지 않으며(구독은 이미 해지된 상태로 남습니다), 다시 요청하면 처음 고른 삭제 사유로 이어서 처리합니다. 삭제된 고객은 조회되지 않고 그 아이디로 다시 등록할 수 없습니다. 구독 기록은 고객 아이디로만 남습니다. 이미 삭제된 고객은 그대로 성공으로 처리합니다.

        Args:
            customer_ids (list[str]):
                고객 아이디 리스트

                최대 100건이며 겹치면 안 됩니다.
            reason (SubscriptionCustomerDeleteReason):
                삭제 사유

                고른 고객 모두에 똑같이 기록합니다.
            reason_detail (str, optional):
                상세 사유

                삭제 사유가 기타일 때만 입력할 수 있으며 500자까지입니다. 저장하지 않고 빌링키 해지 사유로 결제사에만 전달합니다.


        Raises:
            DeleteSubscriptionCustomersError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["customerIds"] = customer_ids
        request_body["reason"] = _serialize_subscription_customer_delete_reason(reason)
        if reason_detail is not None:
            request_body["reasonDetail"] = reason_detail
        query = []
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/customers/delete",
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
        return _deserialize_delete_subscription_customers_response(response.json())
    async def delete_subscription_customers_async(
        self,
        *,
        customer_ids: list[str],
        reason: SubscriptionCustomerDeleteReason,
        reason_detail: Optional[str] = None,
    ) -> DeleteSubscriptionCustomersResponse:
        """구독 고객 일괄 삭제

        고른 고객을 한 번에 삭제합니다. 최대 100건이며 아이디가 겹치면 안 됩니다. 되돌릴 수 없습니다. 고객의 끝나지 않은 구독을 모두 해지하고, 등록된 빌링키를 해지한 뒤 고객을 삭제하며, 삭제하면서 고객의 개인정보(이름·이메일·휴대폰 번호·사업자등록번호·메모·사용자 정의 데이터·결제수단 정보)를 지웁니다. 인보이스가 하나라도 있는 고객은 삭제하지 않고 구독과 빌링키도 그대로 둡니다. 빌링키 해지가 실패한 고객은 삭제하지 않으며(구독은 이미 해지된 상태로 남습니다), 다시 요청하면 처음 고른 삭제 사유로 이어서 처리합니다. 삭제된 고객은 조회되지 않고 그 아이디로 다시 등록할 수 없습니다. 구독 기록은 고객 아이디로만 남습니다. 이미 삭제된 고객은 그대로 성공으로 처리합니다.

        Args:
            customer_ids (list[str]):
                고객 아이디 리스트

                최대 100건이며 겹치면 안 됩니다.
            reason (SubscriptionCustomerDeleteReason):
                삭제 사유

                고른 고객 모두에 똑같이 기록합니다.
            reason_detail (str, optional):
                상세 사유

                삭제 사유가 기타일 때만 입력할 수 있으며 500자까지입니다. 저장하지 않고 빌링키 해지 사유로 결제사에만 전달합니다.


        Raises:
            DeleteSubscriptionCustomersError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["customerIds"] = customer_ids
        request_body["reason"] = _serialize_subscription_customer_delete_reason(reason)
        if reason_detail is not None:
            request_body["reasonDetail"] = reason_detail
        query = []
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/customers/delete",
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
        return _deserialize_delete_subscription_customers_response(response.json())
    def mark_subscription_customers_dormant(
        self,
        *,
        customer_ids: list[str],
    ) -> MarkSubscriptionCustomersDormantResponse:
        """구독 고객 일괄 휴면 전환

        고른 고객을 한 번에 휴면으로 전환합니다. 최대 100건이며 아이디가 겹치면 안 됩니다. 휴면 고객의 구독은 결제일이 와도 새 인보이스를 만들지 않습니다. 이미 만들어진 인보이스와 수동 청구·재시도는 막지 않습니다. 이미 휴면인 고객은 그대로 성공으로 처리합니다. 처리하지 못한 건은 사유를 담고 나머지는 진행합니다.

        Args:
            customer_ids (list[str]):
                고객 아이디 리스트

                최대 100건이며 겹치면 안 됩니다.


        Raises:
            MarkSubscriptionCustomersDormantError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["customerIds"] = customer_ids
        query = []
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/customers/mark-dormant",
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
        return _deserialize_mark_subscription_customers_dormant_response(response.json())
    async def mark_subscription_customers_dormant_async(
        self,
        *,
        customer_ids: list[str],
    ) -> MarkSubscriptionCustomersDormantResponse:
        """구독 고객 일괄 휴면 전환

        고른 고객을 한 번에 휴면으로 전환합니다. 최대 100건이며 아이디가 겹치면 안 됩니다. 휴면 고객의 구독은 결제일이 와도 새 인보이스를 만들지 않습니다. 이미 만들어진 인보이스와 수동 청구·재시도는 막지 않습니다. 이미 휴면인 고객은 그대로 성공으로 처리합니다. 처리하지 못한 건은 사유를 담고 나머지는 진행합니다.

        Args:
            customer_ids (list[str]):
                고객 아이디 리스트

                최대 100건이며 겹치면 안 됩니다.


        Raises:
            MarkSubscriptionCustomersDormantError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["customerIds"] = customer_ids
        query = []
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/customers/mark-dormant",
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
        return _deserialize_mark_subscription_customers_dormant_response(response.json())
    def resume_subscription_customers(
        self,
        *,
        customer_ids: list[str],
    ) -> ResumeSubscriptionCustomersResponse:
        """구독 고객 일괄 재개

        고른 휴면 고객을 한 번에 재개합니다. 최대 100건이며 아이디가 겹치면 안 됩니다. 재개해도 곧바로 결제하지 않으며, 휴면 동안 지난 회차는 청구하지 않고 다음 청구일부터 청구합니다. 이미 활성인 고객은 그대로 성공으로 처리합니다. 처리하지 못한 건은 사유를 담고 나머지는 진행합니다.

        Args:
            customer_ids (list[str]):
                고객 아이디 리스트

                최대 100건이며 겹치면 안 됩니다.


        Raises:
            ResumeSubscriptionCustomersError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["customerIds"] = customer_ids
        query = []
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/customers/resume",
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
        return _deserialize_resume_subscription_customers_response(response.json())
    async def resume_subscription_customers_async(
        self,
        *,
        customer_ids: list[str],
    ) -> ResumeSubscriptionCustomersResponse:
        """구독 고객 일괄 재개

        고른 휴면 고객을 한 번에 재개합니다. 최대 100건이며 아이디가 겹치면 안 됩니다. 재개해도 곧바로 결제하지 않으며, 휴면 동안 지난 회차는 청구하지 않고 다음 청구일부터 청구합니다. 이미 활성인 고객은 그대로 성공으로 처리합니다. 처리하지 못한 건은 사유를 담고 나머지는 진행합니다.

        Args:
            customer_ids (list[str]):
                고객 아이디 리스트

                최대 100건이며 겹치면 안 됩니다.


        Raises:
            ResumeSubscriptionCustomersError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["customerIds"] = customer_ids
        query = []
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/customers/resume",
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
        return _deserialize_resume_subscription_customers_response(response.json())
    def get_subscription_customer(
        self,
        *,
        customer_id: str,
    ) -> GetSubscriptionCustomerResponse:
        """구독 고객 조회

        주어진 아이디로 구독 고객을 조회합니다.

        Args:
            customer_id (str):
                고객 아이디


        Raises:
            GetSubscriptionCustomerError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/customers/{encode_path_parameter(customer_id)}",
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
                error = _deserialize_subscription_customer_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_customer_response(response.json())
    async def get_subscription_customer_async(
        self,
        *,
        customer_id: str,
    ) -> GetSubscriptionCustomerResponse:
        """구독 고객 조회

        주어진 아이디로 구독 고객을 조회합니다.

        Args:
            customer_id (str):
                고객 아이디


        Raises:
            GetSubscriptionCustomerError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/customers/{encode_path_parameter(customer_id)}",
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
                error = _deserialize_subscription_customer_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_customer_response(response.json())
    def update_subscription_customer(
        self,
        *,
        customer_id: str,
        name: Optional[str] = None,
        email: Optional[str] = None,
        phone_number: Optional[str] = None,
        business_registration_number: Optional[str] = None,
        metadata: Optional[Map_String] = None,
        memo: Optional[str] = None,
    ) -> UpdateSubscriptionCustomerResponse:
        """구독 고객 정보 수정

        구독 고객의 정보를 수정합니다. 입력하지 않은 필드는 기존 값을 유지하며, 아이디와 빌링키는 바꿀 수 없습니다.

        Args:
            customer_id (str):
                고객 아이디
            name (str, optional):
                고객명

                null을 보내도 무시됩니다.
            email (str, optional):
                이메일

                변경은 다음 인보이스 메일부터 반영됩니다. null을 보내면 지웁니다.
            phone_number (str, optional):
                휴대폰 번호

                null을 보내면 지웁니다.
            business_registration_number (str, optional):
                사업자등록번호

                null을 보내면 지웁니다.
            metadata (Map_String, optional):
                사용자 정의 데이터

                입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
            memo (str, optional):
                메모

                고객사 내부 메모입니다. null을 보내면 지웁니다.


        Raises:
            UpdateSubscriptionCustomerError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if name is not None:
            request_body["name"] = name
        if email is not None:
            request_body["email"] = email
        if phone_number is not None:
            request_body["phoneNumber"] = phone_number
        if business_registration_number is not None:
            request_body["businessRegistrationNumber"] = business_registration_number
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if memo is not None:
            request_body["memo"] = memo
        query = []
        response = self._sync_client.request(
            "PATCH",
            f"{self._base_url}/customers/{encode_path_parameter(customer_id)}",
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
                error = _deserialize_subscription_customer_email_required_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerEmailRequiredError(error)
            try:
                error = _deserialize_subscription_customer_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_update_subscription_customer_response(response.json())
    async def update_subscription_customer_async(
        self,
        *,
        customer_id: str,
        name: Optional[str] = None,
        email: Optional[str] = None,
        phone_number: Optional[str] = None,
        business_registration_number: Optional[str] = None,
        metadata: Optional[Map_String] = None,
        memo: Optional[str] = None,
    ) -> UpdateSubscriptionCustomerResponse:
        """구독 고객 정보 수정

        구독 고객의 정보를 수정합니다. 입력하지 않은 필드는 기존 값을 유지하며, 아이디와 빌링키는 바꿀 수 없습니다.

        Args:
            customer_id (str):
                고객 아이디
            name (str, optional):
                고객명

                null을 보내도 무시됩니다.
            email (str, optional):
                이메일

                변경은 다음 인보이스 메일부터 반영됩니다. null을 보내면 지웁니다.
            phone_number (str, optional):
                휴대폰 번호

                null을 보내면 지웁니다.
            business_registration_number (str, optional):
                사업자등록번호

                null을 보내면 지웁니다.
            metadata (Map_String, optional):
                사용자 정의 데이터

                입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
            memo (str, optional):
                메모

                고객사 내부 메모입니다. null을 보내면 지웁니다.


        Raises:
            UpdateSubscriptionCustomerError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if name is not None:
            request_body["name"] = name
        if email is not None:
            request_body["email"] = email
        if phone_number is not None:
            request_body["phoneNumber"] = phone_number
        if business_registration_number is not None:
            request_body["businessRegistrationNumber"] = business_registration_number
        if metadata is not None:
            request_body["metadata"] = _serialize_map_string(metadata)
        if memo is not None:
            request_body["memo"] = memo
        query = []
        response = await self._async_client.request(
            "PATCH",
            f"{self._base_url}/customers/{encode_path_parameter(customer_id)}",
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
                error = _deserialize_subscription_customer_email_required_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerEmailRequiredError(error)
            try:
                error = _deserialize_subscription_customer_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_update_subscription_customer_response(response.json())
    def get_subscription_customer_invoices(
        self,
        *,
        customer_id: str,
        page: PageInput,
        from_: Optional[str] = None,
        to: Optional[str] = None,
    ) -> GetSubscriptionCustomerInvoicesResponse:
        """고객의 인보이스 다건 조회

        한 고객의 모든 구독 인보이스를 청구 일시 역순으로 조회합니다.

        Args:
            customer_id (str):
                고객 아이디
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
            GetSubscriptionCustomerInvoicesError: API 호출이 실패한 경우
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
            f"{self._base_url}/customers/{encode_path_parameter(customer_id)}/invoices",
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
                error = _deserialize_subscription_customer_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_customer_invoices_response(response.json())
    async def get_subscription_customer_invoices_async(
        self,
        *,
        customer_id: str,
        page: PageInput,
        from_: Optional[str] = None,
        to: Optional[str] = None,
    ) -> GetSubscriptionCustomerInvoicesResponse:
        """고객의 인보이스 다건 조회

        한 고객의 모든 구독 인보이스를 청구 일시 역순으로 조회합니다.

        Args:
            customer_id (str):
                고객 아이디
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
            GetSubscriptionCustomerInvoicesError: API 호출이 실패한 경우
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
            f"{self._base_url}/customers/{encode_path_parameter(customer_id)}/invoices",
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
                error = _deserialize_subscription_customer_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_customer_invoices_response(response.json())
    def revoke_subscription_customer_payment_method(
        self,
        *,
        customer_id: str,
        reason: Optional[str] = None,
    ) -> RevokeSubscriptionCustomerPaymentMethodResponse:
        """구독 고객 결제수단 해지

        고객의 현재 빌링키를 해지합니다. 구독은 유지되지만 빌링키가 없는 동안에는 청구일이 와도 인보이스를 만들지 않습니다. 빌링키를 다시 등록하면 지난 회차는 청구하지 않고 다음 청구일부터 청구합니다.

        Args:
            customer_id (str):
                고객 아이디
            reason (str, optional):
                해지 사유

                일부 결제사가 필수로 요구하므로 채워 보내는 것을 권장합니다.


        Raises:
            RevokeSubscriptionCustomerPaymentMethodError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if reason is not None:
            request_body["reason"] = reason
        query = []
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/customers/{encode_path_parameter(customer_id)}/payment-method/revoke",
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
                error = _deserialize_subscription_billing_key_has_schedules_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionBillingKeyHasSchedulesError(error)
            try:
                error = _deserialize_subscription_billing_key_revoke_failed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionBillingKeyRevokeFailedError(error)
            try:
                error = _deserialize_subscription_customer_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_revoke_subscription_customer_payment_method_response(response.json())
    async def revoke_subscription_customer_payment_method_async(
        self,
        *,
        customer_id: str,
        reason: Optional[str] = None,
    ) -> RevokeSubscriptionCustomerPaymentMethodResponse:
        """구독 고객 결제수단 해지

        고객의 현재 빌링키를 해지합니다. 구독은 유지되지만 빌링키가 없는 동안에는 청구일이 와도 인보이스를 만들지 않습니다. 빌링키를 다시 등록하면 지난 회차는 청구하지 않고 다음 청구일부터 청구합니다.

        Args:
            customer_id (str):
                고객 아이디
            reason (str, optional):
                해지 사유

                일부 결제사가 필수로 요구하므로 채워 보내는 것을 권장합니다.


        Raises:
            RevokeSubscriptionCustomerPaymentMethodError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if reason is not None:
            request_body["reason"] = reason
        query = []
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/customers/{encode_path_parameter(customer_id)}/payment-method/revoke",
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
                error = _deserialize_subscription_billing_key_has_schedules_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionBillingKeyHasSchedulesError(error)
            try:
                error = _deserialize_subscription_billing_key_revoke_failed_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionBillingKeyRevokeFailedError(error)
            try:
                error = _deserialize_subscription_customer_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_revoke_subscription_customer_payment_method_response(response.json())
    def get_subscription_customer_subscriptions(
        self,
        *,
        customer_id: str,
        page: PageInput,
        status: Optional[SubscriptionStatus] = None,
    ) -> GetSubscriptionCustomerSubscriptionsResponse:
        """고객의 구독 다건 조회

        한 고객의 구독을 생성일 역순으로 조회합니다.

        Args:
            customer_id (str):
                고객 아이디
            page (PageInput):
                페이지 정보
            status (SubscriptionStatus, optional):
                구독 상태


        Raises:
            GetSubscriptionCustomerSubscriptionsError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["page"] = _serialize_page_input(page)
        if status is not None:
            request_body["status"] = _serialize_subscription_status(status)
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/customers/{encode_path_parameter(customer_id)}/subscriptions",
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
                error = _deserialize_subscription_customer_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_customer_subscriptions_response(response.json())
    async def get_subscription_customer_subscriptions_async(
        self,
        *,
        customer_id: str,
        page: PageInput,
        status: Optional[SubscriptionStatus] = None,
    ) -> GetSubscriptionCustomerSubscriptionsResponse:
        """고객의 구독 다건 조회

        한 고객의 구독을 생성일 역순으로 조회합니다.

        Args:
            customer_id (str):
                고객 아이디
            page (PageInput):
                페이지 정보
            status (SubscriptionStatus, optional):
                구독 상태


        Raises:
            GetSubscriptionCustomerSubscriptionsError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["page"] = _serialize_page_input(page)
        if status is not None:
            request_body["status"] = _serialize_subscription_status(status)
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/customers/{encode_path_parameter(customer_id)}/subscriptions",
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
                error = _deserialize_subscription_customer_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionCustomerNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_customer_subscriptions_response(response.json())
