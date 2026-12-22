from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.invoice.subscription_invoice_payment_attempt import SubscriptionInvoicePaymentAttempt, _deserialize_subscription_invoice_payment_attempt, _serialize_subscription_invoice_payment_attempt

@dataclass
class SubscriptionInvoiceEventPaymentSucceeded:
    """결제 승인
    """
    """구독 인보이스 처리내역 내용
    """
    attempt: SubscriptionInvoicePaymentAttempt
    """결제 시도
    """


def _serialize_subscription_invoice_event_payment_succeeded(obj: SubscriptionInvoiceEventPaymentSucceeded) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "PAYMENT_SUCCEEDED"
    entity["attempt"] = _serialize_subscription_invoice_payment_attempt(obj.attempt)
    return entity


def _deserialize_subscription_invoice_event_payment_succeeded(obj: Any) -> SubscriptionInvoiceEventPaymentSucceeded:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "PAYMENT_SUCCEEDED":
        raise ValueError("Expected 'PAYMENT_SUCCEEDED' for type")
    if "attempt" not in obj:
        raise KeyError("Missing required field 'attempt'")
    attempt = obj["attempt"]
    attempt = _deserialize_subscription_invoice_payment_attempt(attempt)
    return SubscriptionInvoiceEventPaymentSucceeded(attempt)
