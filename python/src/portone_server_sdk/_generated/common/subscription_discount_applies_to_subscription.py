from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionDiscountAppliesToSubscription:
    """인보이스 전체에 적용
    """
    pass
    """구독 할인 적용 범위
    """


def _serialize_subscription_discount_applies_to_subscription(obj: SubscriptionDiscountAppliesToSubscription) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION"
    return entity


def _deserialize_subscription_discount_applies_to_subscription(obj: Any) -> SubscriptionDiscountAppliesToSubscription:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION":
        raise ValueError("Expected 'SUBSCRIPTION' for type")
    return SubscriptionDiscountAppliesToSubscription()
