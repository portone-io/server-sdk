from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.page_info import PageInfo, _deserialize_page_info, _serialize_page_info
from ...common.subscription_customer import SubscriptionCustomer, _deserialize_subscription_customer, _serialize_subscription_customer
from ...subscription.customer.subscription_customer_mode_count import SubscriptionCustomerModeCount, _deserialize_subscription_customer_mode_count, _serialize_subscription_customer_mode_count

@dataclass
class GetSubscriptionCustomersResponse:
    """구독 고객 다건 조회 성공 응답
    """
    items: list[SubscriptionCustomer]
    """조회된 고객 리스트
    """
    page: PageInfo
    """페이지 정보

    총 건수는 조회 조건을 모두 적용한 고객 수입니다.
    """
    mode_counts: list[SubscriptionCustomerModeCount]
    """결제 구분별 고객 수

    조회 조건에서 결제 구분 리스트만 빼고 센 고객 수입니다. 해당하는 고객이 없는 구분도 0으로 포함됩니다.
    """


def _serialize_get_subscription_customers_response(obj: GetSubscriptionCustomersResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["items"] = list(map(_serialize_subscription_customer, obj.items))
    entity["page"] = _serialize_page_info(obj.page)
    entity["modeCounts"] = list(map(_serialize_subscription_customer_mode_count, obj.mode_counts))
    return entity


def _deserialize_get_subscription_customers_response(obj: Any) -> GetSubscriptionCustomersResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "items" not in obj:
        raise KeyError("Missing required field 'items'")
    items = obj["items"]
    if not isinstance(items, list):
        raise ValueError("Expected list for items")
    for i, item in enumerate(items):
        item = _deserialize_subscription_customer(item)
        items[i] = item
    if "page" not in obj:
        raise KeyError("Missing required field 'page'")
    page = obj["page"]
    page = _deserialize_page_info(page)
    if "modeCounts" not in obj:
        raise KeyError("Missing required field 'modeCounts'")
    mode_counts = obj["modeCounts"]
    if not isinstance(mode_counts, list):
        raise ValueError("Expected list for mode_counts")
    for i, item in enumerate(mode_counts):
        item = _deserialize_subscription_customer_mode_count(item)
        mode_counts[i] = item
    return GetSubscriptionCustomersResponse(items, page, mode_counts)
