from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionInvoiceEventZeroAmountPaid:
    """0원 완납

    청구 금액이 0원이라 결제 없이 완납했습니다.
    """
    pass
    """구독 인보이스 처리내역 내용
    """


def _serialize_subscription_invoice_event_zero_amount_paid(obj: SubscriptionInvoiceEventZeroAmountPaid) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "ZERO_AMOUNT_PAID"
    return entity


def _deserialize_subscription_invoice_event_zero_amount_paid(obj: Any) -> SubscriptionInvoiceEventZeroAmountPaid:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "ZERO_AMOUNT_PAID":
        raise ValueError("Expected 'ZERO_AMOUNT_PAID' for type")
    return SubscriptionInvoiceEventZeroAmountPaid()
