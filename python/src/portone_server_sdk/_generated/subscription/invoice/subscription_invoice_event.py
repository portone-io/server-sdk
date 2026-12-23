from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.invoice.subscription_invoice_event_detail import SubscriptionInvoiceEventDetail, _deserialize_subscription_invoice_event_detail, _serialize_subscription_invoice_event_detail

@dataclass
class SubscriptionInvoiceEvent:
    """구독 인보이스 처리내역

    인보이스 상태가 바뀐 순간의 기록입니다. 쌓이기만 합니다.
    """
    id: str
    """처리내역 아이디
    """
    occurred_at: str
    """일어난 시각
    (RFC 3339 date-time)
    """
    detail: SubscriptionInvoiceEventDetail
    """내용
    """


def _serialize_subscription_invoice_event(obj: SubscriptionInvoiceEvent) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["id"] = obj.id
    entity["occurredAt"] = obj.occurred_at
    entity["detail"] = _serialize_subscription_invoice_event_detail(obj.detail)
    return entity


def _deserialize_subscription_invoice_event(obj: Any) -> SubscriptionInvoiceEvent:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "id" not in obj:
        raise KeyError("Missing required field 'id'")
    id = obj["id"]
    if not isinstance(id, str):
        raise ValueError("Expected str for id")
    if "occurredAt" not in obj:
        raise KeyError("Missing required field 'occurredAt'")
    occurred_at = obj["occurredAt"]
    if not isinstance(occurred_at, str):
        raise ValueError("Expected str for occurred_at")
    if "detail" not in obj:
        raise KeyError("Missing required field 'detail'")
    detail = obj["detail"]
    detail = _deserialize_subscription_invoice_event_detail(detail)
    return SubscriptionInvoiceEvent(id, occurred_at, detail)
