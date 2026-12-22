from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionInvoiceEmailEventType = Union[Literal["PAID", "REFUNDED"], str]
"""인보이스 메일 유형
"""


def _serialize_subscription_invoice_email_event_type(obj: SubscriptionInvoiceEmailEventType) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_invoice_email_event_type(obj: Any) -> SubscriptionInvoiceEmailEventType:
    return obj
