from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.discount.subscription_discount import SubscriptionDiscount, _deserialize_subscription_discount, _serialize_subscription_discount

@dataclass
class CreateSubscriptionDiscountResponse:
    """구독 할인 생성 성공 응답
    """
    discount: SubscriptionDiscount
    """생성된 구독 할인
    """


def _serialize_create_subscription_discount_response(obj: CreateSubscriptionDiscountResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["discount"] = _serialize_subscription_discount(obj.discount)
    return entity


def _deserialize_create_subscription_discount_response(obj: Any) -> CreateSubscriptionDiscountResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "discount" not in obj:
        raise KeyError("Missing required field 'discount'")
    discount = obj["discount"]
    discount = _deserialize_subscription_discount(discount)
    return CreateSubscriptionDiscountResponse(discount)
