from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_invoice_method import SubscriptionInvoiceMethod, _deserialize_subscription_invoice_method, _serialize_subscription_invoice_method

@dataclass
class SubscriptionInvoiceEventPaymentMethodChanged:
    """결제 수단 변경

    실패한 채로 있는 동안 고객 빌링키가 바뀌었습니다. 다음 재시도는 이 수단으로 나갑니다.
    """
    """구독 인보이스 처리내역 내용
    """
    method: SubscriptionInvoiceMethod
    """바뀐 결제 수단
    """


def _serialize_subscription_invoice_event_payment_method_changed(obj: SubscriptionInvoiceEventPaymentMethodChanged) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "PAYMENT_METHOD_CHANGED"
    entity["method"] = _serialize_subscription_invoice_method(obj.method)
    return entity


def _deserialize_subscription_invoice_event_payment_method_changed(obj: Any) -> SubscriptionInvoiceEventPaymentMethodChanged:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "PAYMENT_METHOD_CHANGED":
        raise ValueError("Expected 'PAYMENT_METHOD_CHANGED' for type")
    if "method" not in obj:
        raise KeyError("Missing required field 'method'")
    method = obj["method"]
    method = _deserialize_subscription_invoice_method(method)
    return SubscriptionInvoiceEventPaymentMethodChanged(method)
