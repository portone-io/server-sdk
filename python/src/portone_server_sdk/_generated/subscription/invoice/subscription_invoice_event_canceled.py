from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionInvoiceEventCanceled:
    """청구 취소
    """
    pass
    """구독 인보이스 처리내역 내용
    """


def _serialize_subscription_invoice_event_canceled(obj: SubscriptionInvoiceEventCanceled) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "CANCELED"
    return entity


def _deserialize_subscription_invoice_event_canceled(obj: Any) -> SubscriptionInvoiceEventCanceled:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "CANCELED":
        raise ValueError("Expected 'CANCELED' for type")
    return SubscriptionInvoiceEventCanceled()
