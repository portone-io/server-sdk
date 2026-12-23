from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionInvoiceStatus = Union[Literal["PENDING", "PAID", "FAILED", "CANCELED", "PAID_MANUALLY"], str]
"""구독 인보이스 상태
"""


def _serialize_subscription_invoice_status(obj: SubscriptionInvoiceStatus) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_invoice_status(obj: Any) -> SubscriptionInvoiceStatus:
    return obj
