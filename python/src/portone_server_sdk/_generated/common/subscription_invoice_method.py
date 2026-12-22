from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionInvoiceMethod = Union[Literal["CARD_BILLING", "PAYPAL_BILLING", "EASY_PAY_BILLING"], str]
"""구독 인보이스 결제 수단
"""


def _serialize_subscription_invoice_method(obj: SubscriptionInvoiceMethod) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_invoice_method(obj: Any) -> SubscriptionInvoiceMethod:
    return obj
