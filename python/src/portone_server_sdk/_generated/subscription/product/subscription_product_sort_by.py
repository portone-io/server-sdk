from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionProductSortBy = Union[Literal["CREATED_AT", "AMOUNT", "ACTIVE_SUBSCRIPTION_COUNT"], str]
"""구독 상품 정렬 기준
"""


def _serialize_subscription_product_sort_by(obj: SubscriptionProductSortBy) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_product_sort_by(obj: Any) -> SubscriptionProductSortBy:
    return obj
