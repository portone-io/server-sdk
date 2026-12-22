from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionDiscountDurationForever:
    """소진 없이 계속 적용
    """
    pass
    """구독 할인 지속 방식
    """


def _serialize_subscription_discount_duration_forever(obj: SubscriptionDiscountDurationForever) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "FOREVER"
    return entity


def _deserialize_subscription_discount_duration_forever(obj: Any) -> SubscriptionDiscountDurationForever:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "FOREVER":
        raise ValueError("Expected 'FOREVER' for type")
    return SubscriptionDiscountDurationForever()
