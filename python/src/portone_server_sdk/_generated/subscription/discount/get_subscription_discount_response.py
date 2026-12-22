from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.discount.subscription_discount import SubscriptionDiscount, _deserialize_subscription_discount, _serialize_subscription_discount

@dataclass
class GetSubscriptionDiscountResponse:
    """구독 할인 조회 성공 응답
    """
    discount: SubscriptionDiscount
    """조회된 구독 할인
    """


def _serialize_get_subscription_discount_response(obj: GetSubscriptionDiscountResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["discount"] = _serialize_subscription_discount(obj.discount)
    return entity


def _deserialize_get_subscription_discount_response(obj: Any) -> GetSubscriptionDiscountResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "discount" not in obj:
        raise KeyError("Missing required field 'discount'")
    discount = obj["discount"]
    discount = _deserialize_subscription_discount(discount)
    return GetSubscriptionDiscountResponse(discount)
