from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionInvoiceTimestampType = Union[Literal["BILLING_AT", "CREATED_AT", "PAID_AT"], str]
"""구독 인보이스 조회 기준 시점
"""


def _serialize_subscription_invoice_timestamp_type(obj: SubscriptionInvoiceTimestampType) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_invoice_timestamp_type(obj: Any) -> SubscriptionInvoiceTimestampType:
    return obj
