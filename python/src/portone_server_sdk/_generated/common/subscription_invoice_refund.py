from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionInvoiceRefund:
    """구독 인보이스 환불

    결제 건이 결제취소 API·콘솔로 취소된 한 건입니다. 부분 취소마다 한 건씩 쌓입니다.
    """
    cancellation_id: str
    """취소 아이디
    """
    amount: int
    """환불 금액
    (int64)
    """
    refunded_at: str
    """환불 시각
    (RFC 3339 date-time)
    """
    reason: Optional[str] = field(default=None)
    """취소 사유
    """


def _serialize_subscription_invoice_refund(obj: SubscriptionInvoiceRefund) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["cancellationId"] = obj.cancellation_id
    entity["amount"] = obj.amount
    entity["refundedAt"] = obj.refunded_at
    if obj.reason is not None:
        entity["reason"] = obj.reason
    return entity


def _deserialize_subscription_invoice_refund(obj: Any) -> SubscriptionInvoiceRefund:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "cancellationId" not in obj:
        raise KeyError("Missing required field 'cancellationId'")
    cancellation_id = obj["cancellationId"]
    if not isinstance(cancellation_id, str):
        raise ValueError("Expected str for cancellation_id")
    if "amount" not in obj:
        raise KeyError("Missing required field 'amount'")
    amount = obj["amount"]
    if not isinstance(amount, int):
        raise ValueError("Expected int for amount")
    if "refundedAt" not in obj:
        raise KeyError("Missing required field 'refundedAt'")
    refunded_at = obj["refundedAt"]
    if not isinstance(refunded_at, str):
        raise ValueError("Expected str for refunded_at")
    if "reason" in obj:
        reason = obj["reason"]
        if not isinstance(reason, str):
            raise ValueError("Expected str for reason")
    else:
        reason = None
    return SubscriptionInvoiceRefund(cancellation_id, amount, refunded_at, reason)
