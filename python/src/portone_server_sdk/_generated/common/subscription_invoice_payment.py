from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription_invoice_payment_failure import SubscriptionInvoicePaymentFailure, _deserialize_subscription_invoice_payment_failure, _serialize_subscription_invoice_payment_failure
from ..common.subscription_invoice_refund import SubscriptionInvoiceRefund, _deserialize_subscription_invoice_refund, _serialize_subscription_invoice_refund

@dataclass
class SubscriptionInvoicePayment:
    """구독 인보이스 결제 정보
    """
    payment_id: str
    """결제 건 아이디
    """
    billing_key: str
    """사용한 빌링키
    """
    attempt_count: int
    """결제 시도 수

    결과를 받은 결제 시도 수입니다. 시도 내역은 인보이스 단건 조회의 처리내역에 있습니다.
    (int32)
    """
    refunds: list[SubscriptionInvoiceRefund]
    """환불 내역

    환불돼도 인보이스 상태는 결제 완료 그대로입니다.
    """
    failure: Optional[SubscriptionInvoicePaymentFailure] = field(default=None)
    """실패 정보

    결제에 실패한 경우에만 존재합니다.
    """
    last_attempted_at: Optional[str] = field(default=None)
    """마지막 결제 시도 시각
    (RFC 3339 date-time)
    """


def _serialize_subscription_invoice_payment(obj: SubscriptionInvoicePayment) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["paymentId"] = obj.payment_id
    entity["billingKey"] = obj.billing_key
    entity["attemptCount"] = obj.attempt_count
    entity["refunds"] = list(map(_serialize_subscription_invoice_refund, obj.refunds))
    if obj.failure is not None:
        entity["failure"] = _serialize_subscription_invoice_payment_failure(obj.failure)
    if obj.last_attempted_at is not None:
        entity["lastAttemptedAt"] = obj.last_attempted_at
    return entity


def _deserialize_subscription_invoice_payment(obj: Any) -> SubscriptionInvoicePayment:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "paymentId" not in obj:
        raise KeyError("Missing required field 'paymentId'")
    payment_id = obj["paymentId"]
    if not isinstance(payment_id, str):
        raise ValueError("Expected str for payment_id")
    if "billingKey" not in obj:
        raise KeyError("Missing required field 'billingKey'")
    billing_key = obj["billingKey"]
    if not isinstance(billing_key, str):
        raise ValueError("Expected str for billing_key")
    if "attemptCount" not in obj:
        raise KeyError("Missing required field 'attemptCount'")
    attempt_count = obj["attemptCount"]
    if not isinstance(attempt_count, int):
        raise ValueError("Expected int for attempt_count")
    if "refunds" not in obj:
        raise KeyError("Missing required field 'refunds'")
    refunds = obj["refunds"]
    if not isinstance(refunds, list):
        raise ValueError("Expected list for refunds")
    for i, item in enumerate(refunds):
        item = _deserialize_subscription_invoice_refund(item)
        refunds[i] = item
    if "failure" in obj:
        failure = obj["failure"]
        failure = _deserialize_subscription_invoice_payment_failure(failure)
    else:
        failure = None
    if "lastAttemptedAt" in obj:
        last_attempted_at = obj["lastAttemptedAt"]
        if not isinstance(last_attempted_at, str):
            raise ValueError("Expected str for last_attempted_at")
    else:
        last_attempted_at = None
    return SubscriptionInvoicePayment(payment_id, billing_key, attempt_count, refunds, failure, last_attempted_at)
