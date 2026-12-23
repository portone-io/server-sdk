from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.page_info import PageInfo, _deserialize_page_info, _serialize_page_info
from ...subscription.discount.subscription_discount import SubscriptionDiscount, _deserialize_subscription_discount, _serialize_subscription_discount

@dataclass
class GetSubscriptionDiscountsResponse:
    """구독 할인 다건 조회 성공 응답
    """
    items: list[SubscriptionDiscount]
    """조회된 구독 할인 리스트
    """
    page: PageInfo
    """페이지 정보
    """


def _serialize_get_subscription_discounts_response(obj: GetSubscriptionDiscountsResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["items"] = list(map(_serialize_subscription_discount, obj.items))
    entity["page"] = _serialize_page_info(obj.page)
    return entity


def _deserialize_get_subscription_discounts_response(obj: Any) -> GetSubscriptionDiscountsResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "items" not in obj:
        raise KeyError("Missing required field 'items'")
    items = obj["items"]
    if not isinstance(items, list):
        raise ValueError("Expected list for items")
    for i, item in enumerate(items):
        item = _deserialize_subscription_discount(item)
        items[i] = item
    if "page" not in obj:
        raise KeyError("Missing required field 'page'")
    page = obj["page"]
    page = _deserialize_page_info(page)
    return GetSubscriptionDiscountsResponse(items, page)
