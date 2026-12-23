from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionSortBy = Union[Literal["CREATED_AT", "BILL_START_DATE", "NEXT_BILLING_AT"], str]
"""구독 정렬 기준
"""


def _serialize_subscription_sort_by(obj: SubscriptionSortBy) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_sort_by(obj: Any) -> SubscriptionSortBy:
    return obj
