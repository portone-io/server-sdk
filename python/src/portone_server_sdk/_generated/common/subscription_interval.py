from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription_interval_unit import SubscriptionIntervalUnit, _deserialize_subscription_interval_unit, _serialize_subscription_interval_unit

@dataclass
class SubscriptionInterval:
    """구독 주기
    """
    unit: SubscriptionIntervalUnit
    """주기 단위
    """
    count: int
    """주기 값

    단위가 월이고 값이 1이면 한 달에 한 번 청구합니다.
    (int32)
    """


def _serialize_subscription_interval(obj: SubscriptionInterval) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["unit"] = _serialize_subscription_interval_unit(obj.unit)
    entity["count"] = obj.count
    return entity


def _deserialize_subscription_interval(obj: Any) -> SubscriptionInterval:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "unit" not in obj:
        raise KeyError("Missing required field 'unit'")
    unit = obj["unit"]
    unit = _deserialize_subscription_interval_unit(unit)
    if "count" not in obj:
        raise KeyError("Missing required field 'count'")
    count = obj["count"]
    if not isinstance(count, int):
        raise ValueError("Expected int for count")
    return SubscriptionInterval(unit, count)
