from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionInvoicePaymentFailureReason = Union[Literal["INSUFFICIENT_FUNDS_OR_LIMIT_EXCEEDED", "CARD_UNAVAILABLE", "CARD_EXPIRED", "DECLINED", "OTHER"], str]
"""구독 인보이스 결제 실패 사유 분류

결제사 실패 메시지를 단어로 묶은 것입니다.
"""


def _serialize_subscription_invoice_payment_failure_reason(obj: SubscriptionInvoicePaymentFailureReason) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_invoice_payment_failure_reason(obj: Any) -> SubscriptionInvoicePaymentFailureReason:
    return obj
