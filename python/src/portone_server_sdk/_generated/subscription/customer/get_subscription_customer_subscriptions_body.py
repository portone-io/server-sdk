from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.page_input import PageInput, _deserialize_page_input, _serialize_page_input
from ...common.subscription_status import SubscriptionStatus, _deserialize_subscription_status, _serialize_subscription_status

@dataclass
class GetSubscriptionCustomerSubscriptionsBody:
    """고객의 구독 다건 조회 입력 정보
    """
    page: PageInput
    """페이지 정보
    """
    store_id: Optional[str] = field(default=None)
    """상점 아이디

    접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
    """
    status: Optional[SubscriptionStatus] = field(default=None)
    """구독 상태
    """


def _serialize_get_subscription_customer_subscriptions_body(obj: GetSubscriptionCustomerSubscriptionsBody) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["page"] = _serialize_page_input(obj.page)
    if obj.store_id is not None:
        entity["storeId"] = obj.store_id
    if obj.status is not None:
        entity["status"] = _serialize_subscription_status(obj.status)
    return entity


def _deserialize_get_subscription_customer_subscriptions_body(obj: Any) -> GetSubscriptionCustomerSubscriptionsBody:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "page" not in obj:
        raise KeyError("Missing required field 'page'")
    page = obj["page"]
    page = _deserialize_page_input(page)
    if "storeId" in obj:
        store_id = obj["storeId"]
        if not isinstance(store_id, str):
            raise ValueError("Expected str for store_id")
    else:
        store_id = None
    if "status" in obj:
        status = obj["status"]
        status = _deserialize_subscription_status(status)
    else:
        status = None
    return GetSubscriptionCustomerSubscriptionsBody(page, store_id, status)
