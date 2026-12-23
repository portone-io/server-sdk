from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription_discount_applies_to import SubscriptionDiscountAppliesTo, _deserialize_subscription_discount_applies_to, _serialize_subscription_discount_applies_to
from ..common.subscription_discount_duration import SubscriptionDiscountDuration, _deserialize_subscription_discount_duration, _serialize_subscription_discount_duration
from ..common.subscription_discount_usage_status import SubscriptionDiscountUsageStatus, _deserialize_subscription_discount_usage_status, _serialize_subscription_discount_usage_status

@dataclass
class SubscriptionDiscountUsage:
    """구독 할인 사용 현황

    구독에 붙어 있는 할인의 적용 범위·지속 방식과 남은 회차, 상태입니다. 할인 금액 조건은 할인 아이디로 조회합니다.
    """
    discount_id: str
    """할인 아이디
    """
    applied_at: str
    """구독에 연결한 시각
    (RFC 3339 date-time)
    """
    status: SubscriptionDiscountUsageStatus
    """사용 상태
    """
    applies_to: SubscriptionDiscountAppliesTo
    """적용 범위
    """
    duration: SubscriptionDiscountDuration
    """지속 방식
    """
    remaining_count: Optional[int] = field(default=None)
    """남은 적용 회차

    소진 없이 계속 적용되는 할인은 없습니다.
    (int32)
    """


def _serialize_subscription_discount_usage(obj: SubscriptionDiscountUsage) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["discountId"] = obj.discount_id
    entity["appliedAt"] = obj.applied_at
    entity["status"] = _serialize_subscription_discount_usage_status(obj.status)
    entity["appliesTo"] = _serialize_subscription_discount_applies_to(obj.applies_to)
    entity["duration"] = _serialize_subscription_discount_duration(obj.duration)
    if obj.remaining_count is not None:
        entity["remainingCount"] = obj.remaining_count
    return entity


def _deserialize_subscription_discount_usage(obj: Any) -> SubscriptionDiscountUsage:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "discountId" not in obj:
        raise KeyError("Missing required field 'discountId'")
    discount_id = obj["discountId"]
    if not isinstance(discount_id, str):
        raise ValueError("Expected str for discount_id")
    if "appliedAt" not in obj:
        raise KeyError("Missing required field 'appliedAt'")
    applied_at = obj["appliedAt"]
    if not isinstance(applied_at, str):
        raise ValueError("Expected str for applied_at")
    if "status" not in obj:
        raise KeyError("Missing required field 'status'")
    status = obj["status"]
    status = _deserialize_subscription_discount_usage_status(status)
    if "appliesTo" not in obj:
        raise KeyError("Missing required field 'appliesTo'")
    applies_to = obj["appliesTo"]
    applies_to = _deserialize_subscription_discount_applies_to(applies_to)
    if "duration" not in obj:
        raise KeyError("Missing required field 'duration'")
    duration = obj["duration"]
    duration = _deserialize_subscription_discount_duration(duration)
    if "remainingCount" in obj:
        remaining_count = obj["remainingCount"]
        if not isinstance(remaining_count, int):
            raise ValueError("Expected int for remaining_count")
    else:
        remaining_count = None
    return SubscriptionDiscountUsage(discount_id, applied_at, status, applies_to, duration, remaining_count)
