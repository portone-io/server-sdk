from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_invoice import SubscriptionInvoice, _deserialize_subscription_invoice, _serialize_subscription_invoice
from ...subscription.invoice.subscription_invoice_event import SubscriptionInvoiceEvent, _deserialize_subscription_invoice_event, _serialize_subscription_invoice_event

@dataclass
class GetSubscriptionInvoiceResponse:
    """구독 인보이스 조회 성공 응답
    """
    invoice: SubscriptionInvoice
    """조회된 인보이스
    """
    events: list[SubscriptionInvoiceEvent]
    """처리내역

    일어난 순서입니다.
    """


def _serialize_get_subscription_invoice_response(obj: GetSubscriptionInvoiceResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["invoice"] = _serialize_subscription_invoice(obj.invoice)
    entity["events"] = list(map(_serialize_subscription_invoice_event, obj.events))
    return entity


def _deserialize_get_subscription_invoice_response(obj: Any) -> GetSubscriptionInvoiceResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "invoice" not in obj:
        raise KeyError("Missing required field 'invoice'")
    invoice = obj["invoice"]
    invoice = _deserialize_subscription_invoice(invoice)
    if "events" not in obj:
        raise KeyError("Missing required field 'events'")
    events = obj["events"]
    if not isinstance(events, list):
        raise ValueError("Expected list for events")
    for i, item in enumerate(events):
        item = _deserialize_subscription_invoice_event(item)
        events[i] = item
    return GetSubscriptionInvoiceResponse(invoice, events)
