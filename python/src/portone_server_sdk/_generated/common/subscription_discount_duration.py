from __future__ import annotations
from typing import Any, Optional, Union
from ..common.subscription_discount_duration_cycles import SubscriptionDiscountDurationCycles, _deserialize_subscription_discount_duration_cycles, _serialize_subscription_discount_duration_cycles
from ..common.subscription_discount_duration_forever import SubscriptionDiscountDurationForever, _deserialize_subscription_discount_duration_forever, _serialize_subscription_discount_duration_forever
from ..common.subscription_discount_duration_once import SubscriptionDiscountDurationOnce, _deserialize_subscription_discount_duration_once, _serialize_subscription_discount_duration_once

SubscriptionDiscountDuration = Union[SubscriptionDiscountDurationCycles, SubscriptionDiscountDurationForever, SubscriptionDiscountDurationOnce, dict]


def _serialize_subscription_discount_duration(obj: SubscriptionDiscountDuration) -> Any:
    if isinstance(obj, dict):
        return obj
    if isinstance(obj, SubscriptionDiscountDurationCycles):
        return _serialize_subscription_discount_duration_cycles(obj)
    if isinstance(obj, SubscriptionDiscountDurationForever):
        return _serialize_subscription_discount_duration_forever(obj)
    if isinstance(obj, SubscriptionDiscountDurationOnce):
        return _serialize_subscription_discount_duration_once(obj)


def _deserialize_subscription_discount_duration(obj: Any) -> SubscriptionDiscountDuration:
    try:
        return _deserialize_subscription_discount_duration_cycles(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_discount_duration_forever(obj)
    except Exception:
        pass
    try:
        return _deserialize_subscription_discount_duration_once(obj)
    except Exception:
        pass
    raise ValueError("Expected SubscriptionDiscountDuration")
