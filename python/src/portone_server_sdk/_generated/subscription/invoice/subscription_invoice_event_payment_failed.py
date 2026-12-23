from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.invoice.subscription_invoice_payment_attempt import SubscriptionInvoicePaymentAttempt, _deserialize_subscription_invoice_payment_attempt, _serialize_subscription_invoice_payment_attempt
from ...common.subscription_invoice_payment_failure import SubscriptionInvoicePaymentFailure, _deserialize_subscription_invoice_payment_failure, _serialize_subscription_invoice_payment_failure

@dataclass
class SubscriptionInvoiceEventPaymentFailed:
    """결제 실패
    """
    """구독 인보이스 처리내역 내용
    """
    attempt: SubscriptionInvoicePaymentAttempt
    """결제 시도
    """
    failure: SubscriptionInvoicePaymentFailure
    """실패 정보
    """


def _serialize_subscription_invoice_event_payment_failed(obj: SubscriptionInvoiceEventPaymentFailed) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "PAYMENT_FAILED"
    entity["attempt"] = _serialize_subscription_invoice_payment_attempt(obj.attempt)
    entity["failure"] = _serialize_subscription_invoice_payment_failure(obj.failure)
    return entity


def _deserialize_subscription_invoice_event_payment_failed(obj: Any) -> SubscriptionInvoiceEventPaymentFailed:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "PAYMENT_FAILED":
        raise ValueError("Expected 'PAYMENT_FAILED' for type")
    if "attempt" not in obj:
        raise KeyError("Missing required field 'attempt'")
    attempt = obj["attempt"]
    attempt = _deserialize_subscription_invoice_payment_attempt(attempt)
    if "failure" not in obj:
        raise KeyError("Missing required field 'failure'")
    failure = obj["failure"]
    failure = _deserialize_subscription_invoice_payment_failure(failure)
    return SubscriptionInvoiceEventPaymentFailed(attempt, failure)
