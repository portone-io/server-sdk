from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_invoice import SubscriptionInvoice, _deserialize_subscription_invoice, _serialize_subscription_invoice

@dataclass
class CreateSubscriptionInvoiceResponse:
    """구독 인보이스 수동 청구 성공 응답
    """
    invoice: SubscriptionInvoice
    """생성된 인보이스
    """


def _serialize_create_subscription_invoice_response(obj: CreateSubscriptionInvoiceResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["invoice"] = _serialize_subscription_invoice(obj.invoice)
    return entity


def _deserialize_create_subscription_invoice_response(obj: Any) -> CreateSubscriptionInvoiceResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "invoice" not in obj:
        raise KeyError("Missing required field 'invoice'")
    invoice = obj["invoice"]
    invoice = _deserialize_subscription_invoice(invoice)
    return CreateSubscriptionInvoiceResponse(invoice)
