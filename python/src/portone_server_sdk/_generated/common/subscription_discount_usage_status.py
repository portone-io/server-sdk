from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionDiscountUsageStatus = Union[Literal["ACTIVE", "EXHAUSTED", "REMOVED"], str]
"""구독 할인 사용 상태
"""


def _serialize_subscription_discount_usage_status(obj: SubscriptionDiscountUsageStatus) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_discount_usage_status(obj: Any) -> SubscriptionDiscountUsageStatus:
    return obj
