from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionDiscountDurationCycles:
    """지정한 회차만큼 적용
    """
    """구독 할인 지속 방식
    """
    count: int
    """적용 회차 수
    (int32)
    """


def _serialize_subscription_discount_duration_cycles(obj: SubscriptionDiscountDurationCycles) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "CYCLES"
    entity["count"] = obj.count
    return entity


def _deserialize_subscription_discount_duration_cycles(obj: Any) -> SubscriptionDiscountDurationCycles:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "CYCLES":
        raise ValueError("Expected 'CYCLES' for type")
    if "count" not in obj:
        raise KeyError("Missing required field 'count'")
    count = obj["count"]
    if not isinstance(count, int):
        raise ValueError("Expected int for count")
    return SubscriptionDiscountDurationCycles(count)
