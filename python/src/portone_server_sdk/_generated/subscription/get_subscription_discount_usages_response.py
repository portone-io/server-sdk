from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription_discount_usage import SubscriptionDiscountUsage, _deserialize_subscription_discount_usage, _serialize_subscription_discount_usage

@dataclass
class GetSubscriptionDiscountUsagesResponse:
    """구독에 붙은 할인 조회 성공 응답
    """
    items: list[SubscriptionDiscountUsage]
    """붙어 있는 할인
    """


def _serialize_get_subscription_discount_usages_response(obj: GetSubscriptionDiscountUsagesResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["items"] = list(map(_serialize_subscription_discount_usage, obj.items))
    return entity


def _deserialize_get_subscription_discount_usages_response(obj: Any) -> GetSubscriptionDiscountUsagesResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "items" not in obj:
        raise KeyError("Missing required field 'items'")
    items = obj["items"]
    if not isinstance(items, list):
        raise ValueError("Expected list for items")
    for i, item in enumerate(items):
        item = _deserialize_subscription_discount_usage(item)
        items[i] = item
    return GetSubscriptionDiscountUsagesResponse(items)
