from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionInvoiceSortBy = Union[Literal["BILLING_AT", "CREATED_AT", "PAID_AT", "TOTAL_AMOUNT", "LAST_ATTEMPTED_AT"], str]
"""구독 인보이스 정렬 기준
"""


def _serialize_subscription_invoice_sort_by(obj: SubscriptionInvoiceSortBy) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_invoice_sort_by(obj: Any) -> SubscriptionInvoiceSortBy:
    return obj
