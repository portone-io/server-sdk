from __future__ import annotations
from typing import Any, Literal, Optional, Union

SubscriptionInvoiceEmailFailureReason = Union[Literal["SENDER_DOMAIN_NOT_VERIFIED", "SEND_FAILED", "INTERNAL_ERROR"], str]
"""인보이스 메일 발송 실패 사유
"""


def _serialize_subscription_invoice_email_failure_reason(obj: SubscriptionInvoiceEmailFailureReason) -> Any:
    if isinstance(obj, dict):
        return obj
    return obj


def _deserialize_subscription_invoice_email_failure_reason(obj: Any) -> SubscriptionInvoiceEmailFailureReason:
    return obj
