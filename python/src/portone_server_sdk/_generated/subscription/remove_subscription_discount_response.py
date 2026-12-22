from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription import Subscription, _deserialize_subscription, _serialize_subscription

@dataclass
class RemoveSubscriptionDiscountResponse:
    """구독 할인 제거 성공 응답
    """
    subscription: Subscription
    """반영된 구독
    """


def _serialize_remove_subscription_discount_response(obj: RemoveSubscriptionDiscountResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["subscription"] = _serialize_subscription(obj.subscription)
    return entity


def _deserialize_remove_subscription_discount_response(obj: Any) -> RemoveSubscriptionDiscountResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "subscription" not in obj:
        raise KeyError("Missing required field 'subscription'")
    subscription = obj["subscription"]
    subscription = _deserialize_subscription(subscription)
    return RemoveSubscriptionDiscountResponse(subscription)
