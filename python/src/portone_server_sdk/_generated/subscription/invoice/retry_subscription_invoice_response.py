from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_invoice import SubscriptionInvoice, _deserialize_subscription_invoice, _serialize_subscription_invoice

@dataclass
class RetrySubscriptionInvoiceResponse:
    """구독 인보이스 결제 재시도 성공 응답
    """
    invoice: SubscriptionInvoice
    """반영된 인보이스
    """


def _serialize_retry_subscription_invoice_response(obj: RetrySubscriptionInvoiceResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["invoice"] = _serialize_subscription_invoice(obj.invoice)
    return entity


def _deserialize_retry_subscription_invoice_response(obj: Any) -> RetrySubscriptionInvoiceResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "invoice" not in obj:
        raise KeyError("Missing required field 'invoice'")
    invoice = obj["invoice"]
    invoice = _deserialize_subscription_invoice(invoice)
    return RetrySubscriptionInvoiceResponse(invoice)
