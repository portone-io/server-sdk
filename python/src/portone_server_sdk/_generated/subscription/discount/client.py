from __future__ import annotations
import httpx
import json
from httpx import AsyncClient, Client as SyncClient
from ...._user_agent import USER_AGENT
from typing import Optional
from ...errors import ForbiddenError, InvalidRequestError, SubscriptionDiscountAlreadyExistsError, SubscriptionDiscountNotFoundError, UnauthorizedError, UnknownError
from ...common.forbidden_error import _deserialize_forbidden_error
from ...common.invalid_request_error import _deserialize_invalid_request_error
from ...subscription.discount.subscription_discount_already_exists_error import _deserialize_subscription_discount_already_exists_error
from ...common.subscription_discount_not_found_error import _deserialize_subscription_discount_not_found_error
from ...common.unauthorized_error import _deserialize_unauthorized_error
from ...subscription.discount.archive_subscription_discount_response import ArchiveSubscriptionDiscountResponse, _deserialize_archive_subscription_discount_response, _serialize_archive_subscription_discount_response
from ...subscription.discount.create_subscription_discount_response import CreateSubscriptionDiscountResponse, _deserialize_create_subscription_discount_response, _serialize_create_subscription_discount_response
from ...common.currency import Currency, _deserialize_currency, _serialize_currency
from ...subscription.discount.get_subscription_discount_response import GetSubscriptionDiscountResponse, _deserialize_get_subscription_discount_response, _serialize_get_subscription_discount_response
from ...subscription.discount.get_subscription_discounts_response import GetSubscriptionDiscountsResponse, _deserialize_get_subscription_discounts_response, _serialize_get_subscription_discounts_response
from ...common.page_input import PageInput, _deserialize_page_input, _serialize_page_input
from ...common.subscription_discount_type import SubscriptionDiscountType, _deserialize_subscription_discount_type, _serialize_subscription_discount_type
from ...subscription.discount.unarchive_subscription_discount_response import UnarchiveSubscriptionDiscountResponse, _deserialize_unarchive_subscription_discount_response, _serialize_unarchive_subscription_discount_response
from ...subscription.discount.update_subscription_discount_response import UpdateSubscriptionDiscountResponse, _deserialize_update_subscription_discount_response, _serialize_update_subscription_discount_response
from ...._api_path import encode_path_parameter
class DiscountClient:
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
    def get_subscription_discounts(
        self,
        *,
        page: PageInput,
        archived: Optional[bool] = None,
    ) -> GetSubscriptionDiscountsResponse:
        """구독 할인 다건 조회

        조건에 맞는 구독 할인 리스트를 조회합니다.

        Args:
            page (PageInput):
                페이지 정보
            archived (bool, optional):
                보관한 할인 포함 여부

                미입력이거나 true면 보관한 할인도 포함해 조회하고, false면 보관하지 않은 할인만 조회합니다.


        Raises:
            GetSubscriptionDiscountsError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["page"] = _serialize_page_input(page)
        if archived is not None:
            request_body["archived"] = archived
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/discounts",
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
        return _deserialize_get_subscription_discounts_response(response.json())
    async def get_subscription_discounts_async(
        self,
        *,
        page: PageInput,
        archived: Optional[bool] = None,
    ) -> GetSubscriptionDiscountsResponse:
        """구독 할인 다건 조회

        조건에 맞는 구독 할인 리스트를 조회합니다.

        Args:
            page (PageInput):
                페이지 정보
            archived (bool, optional):
                보관한 할인 포함 여부

                미입력이거나 true면 보관한 할인도 포함해 조회하고, false면 보관하지 않은 할인만 조회합니다.


        Raises:
            GetSubscriptionDiscountsError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["page"] = _serialize_page_input(page)
        if archived is not None:
            request_body["archived"] = archived
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/discounts",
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
        return _deserialize_get_subscription_discounts_response(response.json())
    def create_subscription_discount(
        self,
        *,
        id: Optional[str] = None,
        name: str,
        type: SubscriptionDiscountType,
        value: int,
        currency: Optional[Currency] = None,
        redeem_by: Optional[str] = None,
    ) -> CreateSubscriptionDiscountResponse:
        """구독 할인 생성

        구독에 붙여 인보이스 금액을 깎는 할인을 생성합니다.

        Args:
            id (str, optional):
                할인 아이디

                미입력 시 자동 생성됩니다.
            name (str):
                할인명
            type (SubscriptionDiscountType):
                할인 유형
            value (int):
                할인 값

                정률은 1~100, 정액은 금액입니다.
                (int64)
            currency (Currency, optional):
                통화

                정액 할인에만 입력합니다. KRW, USD, JPY만 지원합니다.
            redeem_by (str, optional):
                적용 마감일

                날짜를 나타내는 문자열로, `yyyy-MM-dd` 형식을 따릅니다.
                (yyyy-MM-dd)


        Raises:
            CreateSubscriptionDiscountError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if id is not None:
            request_body["id"] = id
        request_body["name"] = name
        request_body["type"] = _serialize_subscription_discount_type(type)
        request_body["value"] = value
        if currency is not None:
            request_body["currency"] = _serialize_currency(currency)
        if redeem_by is not None:
            request_body["redeemBy"] = redeem_by
        query = []
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/discounts",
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
                error = _deserialize_subscription_discount_already_exists_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountAlreadyExistsError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_create_subscription_discount_response(response.json())
    async def create_subscription_discount_async(
        self,
        *,
        id: Optional[str] = None,
        name: str,
        type: SubscriptionDiscountType,
        value: int,
        currency: Optional[Currency] = None,
        redeem_by: Optional[str] = None,
    ) -> CreateSubscriptionDiscountResponse:
        """구독 할인 생성

        구독에 붙여 인보이스 금액을 깎는 할인을 생성합니다.

        Args:
            id (str, optional):
                할인 아이디

                미입력 시 자동 생성됩니다.
            name (str):
                할인명
            type (SubscriptionDiscountType):
                할인 유형
            value (int):
                할인 값

                정률은 1~100, 정액은 금액입니다.
                (int64)
            currency (Currency, optional):
                통화

                정액 할인에만 입력합니다. KRW, USD, JPY만 지원합니다.
            redeem_by (str, optional):
                적용 마감일

                날짜를 나타내는 문자열로, `yyyy-MM-dd` 형식을 따릅니다.
                (yyyy-MM-dd)


        Raises:
            CreateSubscriptionDiscountError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if id is not None:
            request_body["id"] = id
        request_body["name"] = name
        request_body["type"] = _serialize_subscription_discount_type(type)
        request_body["value"] = value
        if currency is not None:
            request_body["currency"] = _serialize_currency(currency)
        if redeem_by is not None:
            request_body["redeemBy"] = redeem_by
        query = []
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/discounts",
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
                error = _deserialize_subscription_discount_already_exists_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountAlreadyExistsError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_create_subscription_discount_response(response.json())
    def get_subscription_discount(
        self,
        *,
        discount_id: str,
    ) -> GetSubscriptionDiscountResponse:
        """구독 할인 조회

        주어진 아이디로 구독 할인을 조회합니다. 보관된 할인도 조회됩니다.

        Args:
            discount_id (str):
                구독 할인 아이디


        Raises:
            GetSubscriptionDiscountError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/discounts/{encode_path_parameter(discount_id)}",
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
                error = _deserialize_subscription_discount_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_discount_response(response.json())
    async def get_subscription_discount_async(
        self,
        *,
        discount_id: str,
    ) -> GetSubscriptionDiscountResponse:
        """구독 할인 조회

        주어진 아이디로 구독 할인을 조회합니다. 보관된 할인도 조회됩니다.

        Args:
            discount_id (str):
                구독 할인 아이디


        Raises:
            GetSubscriptionDiscountError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/discounts/{encode_path_parameter(discount_id)}",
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
                error = _deserialize_subscription_discount_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_discount_response(response.json())
    def update_subscription_discount(
        self,
        *,
        discount_id: str,
        name: Optional[str] = None,
    ) -> UpdateSubscriptionDiscountResponse:
        """구독 할인 수정

        구독 할인의 이름을 수정합니다. 적용 마감일이 지난 할인도 이름은 바꿀 수 있습니다. 할인 조건과 적용 마감일은 생성 후 바꿀 수 없으므로 바꾸려면 새 할인을 만들어야 합니다.

        Args:
            discount_id (str):
                구독 할인 아이디
            name (str, optional):
                할인명


        Raises:
            UpdateSubscriptionDiscountError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if name is not None:
            request_body["name"] = name
        query = []
        response = self._sync_client.request(
            "PATCH",
            f"{self._base_url}/discounts/{encode_path_parameter(discount_id)}",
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
                error = _deserialize_subscription_discount_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_update_subscription_discount_response(response.json())
    async def update_subscription_discount_async(
        self,
        *,
        discount_id: str,
        name: Optional[str] = None,
    ) -> UpdateSubscriptionDiscountResponse:
        """구독 할인 수정

        구독 할인의 이름을 수정합니다. 적용 마감일이 지난 할인도 이름은 바꿀 수 있습니다. 할인 조건과 적용 마감일은 생성 후 바꿀 수 없으므로 바꾸려면 새 할인을 만들어야 합니다.

        Args:
            discount_id (str):
                구독 할인 아이디
            name (str, optional):
                할인명


        Raises:
            UpdateSubscriptionDiscountError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if name is not None:
            request_body["name"] = name
        query = []
        response = await self._async_client.request(
            "PATCH",
            f"{self._base_url}/discounts/{encode_path_parameter(discount_id)}",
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
                error = _deserialize_subscription_discount_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_update_subscription_discount_response(response.json())
    def archive_subscription_discount(
        self,
        *,
        discount_id: str,
    ) -> ArchiveSubscriptionDiscountResponse:
        """구독 할인 보관

        구독 할인을 보관합니다. 보관된 할인은 새로 붙일 수 없고, 이미 붙은 구독에서는 잔여 회차까지 적용됩니다.

        Args:
            discount_id (str):
                구독 할인 아이디


        Raises:
            ArchiveSubscriptionDiscountError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/discounts/{encode_path_parameter(discount_id)}/archive",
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
                error = _deserialize_subscription_discount_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_archive_subscription_discount_response(response.json())
    async def archive_subscription_discount_async(
        self,
        *,
        discount_id: str,
    ) -> ArchiveSubscriptionDiscountResponse:
        """구독 할인 보관

        구독 할인을 보관합니다. 보관된 할인은 새로 붙일 수 없고, 이미 붙은 구독에서는 잔여 회차까지 적용됩니다.

        Args:
            discount_id (str):
                구독 할인 아이디


        Raises:
            ArchiveSubscriptionDiscountError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/discounts/{encode_path_parameter(discount_id)}/archive",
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
                error = _deserialize_subscription_discount_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_archive_subscription_discount_response(response.json())
    def unarchive_subscription_discount(
        self,
        *,
        discount_id: str,
    ) -> UnarchiveSubscriptionDiscountResponse:
        """구독 할인 보관 해제

        보관된 구독 할인의 보관을 해제해 다시 구독에 붙일 수 있게 합니다.

        Args:
            discount_id (str):
                구독 할인 아이디


        Raises:
            UnarchiveSubscriptionDiscountError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/discounts/{encode_path_parameter(discount_id)}/unarchive",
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
                error = _deserialize_subscription_discount_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_unarchive_subscription_discount_response(response.json())
    async def unarchive_subscription_discount_async(
        self,
        *,
        discount_id: str,
    ) -> UnarchiveSubscriptionDiscountResponse:
        """구독 할인 보관 해제

        보관된 구독 할인의 보관을 해제해 다시 구독에 붙일 수 있게 합니다.

        Args:
            discount_id (str):
                구독 할인 아이디


        Raises:
            UnarchiveSubscriptionDiscountError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/discounts/{encode_path_parameter(discount_id)}/unarchive",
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
                error = _deserialize_subscription_discount_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionDiscountNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_unarchive_subscription_discount_response(response.json())
