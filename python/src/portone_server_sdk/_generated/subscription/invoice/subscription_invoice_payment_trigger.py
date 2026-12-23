from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionInvoicePaymentTrigger = Union[Literal["ISSUE", "RETRY", "REGISTRATION"], str]
"""구독 인보이스 결제 시도 계기
"""


def _serialize_subscription_invoice_payment_trigger(obj: SubscriptionInvoicePaymentTrigger) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_invoice_payment_trigger(obj: Any) -> SubscriptionInvoicePaymentTrigger:
    return obj
