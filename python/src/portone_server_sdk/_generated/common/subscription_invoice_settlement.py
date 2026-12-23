from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription_invoice_settlement_method import SubscriptionInvoiceSettlementMethod, _deserialize_subscription_invoice_settlement_method, _serialize_subscription_invoice_settlement_method

@dataclass
class SubscriptionInvoiceSettlement:
    """구독 인보이스 수동 완납 정보
    """
    method: SubscriptionInvoiceSettlementMethod
    """완납 방법
    """
    depositor_name: Optional[str] = field(default=None)
    """입금자명
    """


def _serialize_subscription_invoice_settlement(obj: SubscriptionInvoiceSettlement) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["method"] = _serialize_subscription_invoice_settlement_method(obj.method)
    if obj.depositor_name is not None:
        entity["depositorName"] = obj.depositor_name
    return entity


def _deserialize_subscription_invoice_settlement(obj: Any) -> SubscriptionInvoiceSettlement:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "method" not in obj:
        raise KeyError("Missing required field 'method'")
    method = obj["method"]
    method = _deserialize_subscription_invoice_settlement_method(method)
    if "depositorName" in obj:
        depositor_name = obj["depositorName"]
        if not isinstance(depositor_name, str):
            raise ValueError("Expected str for depositor_name")
    else:
        depositor_name = None
    return SubscriptionInvoiceSettlement(method, depositor_name)
