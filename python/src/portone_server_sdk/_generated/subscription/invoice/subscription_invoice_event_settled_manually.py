from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_invoice_settlement_method import SubscriptionInvoiceSettlementMethod, _deserialize_subscription_invoice_settlement_method, _serialize_subscription_invoice_settlement_method

@dataclass
class SubscriptionInvoiceEventSettledManually:
    """수동 완납

    처리내역 시각은 처리한 시각이고, 실제 입금 시각은 paidAt입니다.
    """
    """구독 인보이스 처리내역 내용
    """
    method: SubscriptionInvoiceSettlementMethod
    """완납 방법
    """
    paid_at: str
    """입금 시각
    (RFC 3339 date-time)
    """
    depositor_name: Optional[str] = field(default=None)
    """입금자명
    """


def _serialize_subscription_invoice_event_settled_manually(obj: SubscriptionInvoiceEventSettledManually) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SETTLED_MANUALLY"
    entity["method"] = _serialize_subscription_invoice_settlement_method(obj.method)
    entity["paidAt"] = obj.paid_at
    if obj.depositor_name is not None:
        entity["depositorName"] = obj.depositor_name
    return entity


def _deserialize_subscription_invoice_event_settled_manually(obj: Any) -> SubscriptionInvoiceEventSettledManually:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SETTLED_MANUALLY":
        raise ValueError("Expected 'SETTLED_MANUALLY' for type")
    if "method" not in obj:
        raise KeyError("Missing required field 'method'")
    method = obj["method"]
    method = _deserialize_subscription_invoice_settlement_method(method)
    if "paidAt" not in obj:
        raise KeyError("Missing required field 'paidAt'")
    paid_at = obj["paidAt"]
    if not isinstance(paid_at, str):
        raise ValueError("Expected str for paid_at")
    if "depositorName" in obj:
        depositor_name = obj["depositorName"]
        if not isinstance(depositor_name, str):
            raise ValueError("Expected str for depositor_name")
    else:
        depositor_name = None
    return SubscriptionInvoiceEventSettledManually(method, paid_at, depositor_name)
