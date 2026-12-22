from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_invoice_refund import SubscriptionInvoiceRefund, _deserialize_subscription_invoice_refund, _serialize_subscription_invoice_refund

@dataclass
class SubscriptionInvoiceEventPaymentRefunded:
    """결제 환불

    결제 건이 취소됐습니다. 부분 취소마다 한 줄입니다.
    """
    """구독 인보이스 처리내역 내용
    """
    refund: SubscriptionInvoiceRefund
    """환불
    """


def _serialize_subscription_invoice_event_payment_refunded(obj: SubscriptionInvoiceEventPaymentRefunded) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "PAYMENT_REFUNDED"
    entity["refund"] = _serialize_subscription_invoice_refund(obj.refund)
    return entity


def _deserialize_subscription_invoice_event_payment_refunded(obj: Any) -> SubscriptionInvoiceEventPaymentRefunded:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "PAYMENT_REFUNDED":
        raise ValueError("Expected 'PAYMENT_REFUNDED' for type")
    if "refund" not in obj:
        raise KeyError("Missing required field 'refund'")
    refund = obj["refund"]
    refund = _deserialize_subscription_invoice_refund(refund)
    return SubscriptionInvoiceEventPaymentRefunded(refund)
