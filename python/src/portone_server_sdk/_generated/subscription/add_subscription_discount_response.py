from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription import Subscription, _deserialize_subscription, _serialize_subscription

@dataclass
class AddSubscriptionDiscountResponse:
    """구독 할인 추가 성공 응답
    """
    subscription: Subscription
    """반영된 구독
    """


def _serialize_add_subscription_discount_response(obj: AddSubscriptionDiscountResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["subscription"] = _serialize_subscription(obj.subscription)
    return entity


def _deserialize_add_subscription_discount_response(obj: Any) -> AddSubscriptionDiscountResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "subscription" not in obj:
        raise KeyError("Missing required field 'subscription'")
    subscription = obj["subscription"]
    subscription = _deserialize_subscription(subscription)
    return AddSubscriptionDiscountResponse(subscription)
