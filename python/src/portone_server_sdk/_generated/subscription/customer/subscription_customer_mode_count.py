from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.customer.subscription_customer_mode_filter import SubscriptionCustomerModeFilter, _deserialize_subscription_customer_mode_filter, _serialize_subscription_customer_mode_filter

@dataclass
class SubscriptionCustomerModeCount:
    """결제 구분별 구독 고객 수
    """
    mode: SubscriptionCustomerModeFilter
    """결제 구분
    """
    count: int
    """고객 수
    (int32)
    """


def _serialize_subscription_customer_mode_count(obj: SubscriptionCustomerModeCount) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["mode"] = _serialize_subscription_customer_mode_filter(obj.mode)
    entity["count"] = obj.count
    return entity


def _deserialize_subscription_customer_mode_count(obj: Any) -> SubscriptionCustomerModeCount:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "mode" not in obj:
        raise KeyError("Missing required field 'mode'")
    mode = obj["mode"]
    mode = _deserialize_subscription_customer_mode_filter(mode)
    if "count" not in obj:
        raise KeyError("Missing required field 'count'")
    count = obj["count"]
    if not isinstance(count, int):
        raise ValueError("Expected int for count")
    return SubscriptionCustomerModeCount(mode, count)
