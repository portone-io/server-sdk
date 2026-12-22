from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionInvoicePaymentFailureType = Union[Literal["PG_PROVIDER", "BILLING_KEY_NOT_FOUND", "BILLING_KEY_ALREADY_DELETED", "CHANNEL_NOT_FOUND", "MAX_TRANSACTION_COUNT_REACHED", "INVALID_REQUEST", "PORTONE_ERROR"], str]
"""구독 인보이스 결제 실패 유형
"""


def _serialize_subscription_invoice_payment_failure_type(obj: SubscriptionInvoicePaymentFailureType) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_invoice_payment_failure_type(obj: Any) -> SubscriptionInvoicePaymentFailureType:
    return obj
