from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionDiscountDurationOnce:
    """한 회차만 적용
    """
    pass
    """구독 할인 지속 방식
    """


def _serialize_subscription_discount_duration_once(obj: SubscriptionDiscountDurationOnce) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "ONCE"
    return entity


def _deserialize_subscription_discount_duration_once(obj: Any) -> SubscriptionDiscountDurationOnce:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "ONCE":
        raise ValueError("Expected 'ONCE' for type")
    return SubscriptionDiscountDurationOnce()
