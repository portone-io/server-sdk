from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription_status import SubscriptionStatus, _deserialize_subscription_status, _serialize_subscription_status

@dataclass
class SubscriptionStatusCount:
    """구독 상태별 건수
    """
    status: SubscriptionStatus
    """구독 상태
    """
    count: int
    """건수
    (int64)
    """


def _serialize_subscription_status_count(obj: SubscriptionStatusCount) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["status"] = _serialize_subscription_status(obj.status)
    entity["count"] = obj.count
    return entity


def _deserialize_subscription_status_count(obj: Any) -> SubscriptionStatusCount:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "status" not in obj:
        raise KeyError("Missing required field 'status'")
    status = obj["status"]
    status = _deserialize_subscription_status(status)
    if "count" not in obj:
        raise KeyError("Missing required field 'count'")
    count = obj["count"]
    if not isinstance(count, int):
        raise ValueError("Expected int for count")
    return SubscriptionStatusCount(status, count)
