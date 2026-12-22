from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription_discount_applies_to import SubscriptionDiscountAppliesTo, _deserialize_subscription_discount_applies_to, _serialize_subscription_discount_applies_to
from ..common.subscription_discount_duration import SubscriptionDiscountDuration, _deserialize_subscription_discount_duration, _serialize_subscription_discount_duration

@dataclass
class SubscriptionDiscountApplication:
    """구독에 붙일 할인
    """
    discount_id: str
    """할인 아이디
    """
    applies_to: SubscriptionDiscountAppliesTo
    """적용 범위
    """
    duration: SubscriptionDiscountDuration
    """지속 방식
    """


def _serialize_subscription_discount_application(obj: SubscriptionDiscountApplication) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["discountId"] = obj.discount_id
    entity["appliesTo"] = _serialize_subscription_discount_applies_to(obj.applies_to)
    entity["duration"] = _serialize_subscription_discount_duration(obj.duration)
    return entity


def _deserialize_subscription_discount_application(obj: Any) -> SubscriptionDiscountApplication:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "discountId" not in obj:
        raise KeyError("Missing required field 'discountId'")
    discount_id = obj["discountId"]
    if not isinstance(discount_id, str):
        raise ValueError("Expected str for discount_id")
    if "appliesTo" not in obj:
        raise KeyError("Missing required field 'appliesTo'")
    applies_to = obj["appliesTo"]
    applies_to = _deserialize_subscription_discount_applies_to(applies_to)
    if "duration" not in obj:
        raise KeyError("Missing required field 'duration'")
    duration = obj["duration"]
    duration = _deserialize_subscription_discount_duration(duration)
    return SubscriptionDiscountApplication(discount_id, applies_to, duration)
