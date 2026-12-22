from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionDiscountType = Union[Literal["PERCENT", "AMOUNT"], str]
"""구독 할인 유형
"""


def _serialize_subscription_discount_type(obj: SubscriptionDiscountType) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_discount_type(obj: Any) -> SubscriptionDiscountType:
    return obj
