from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription import Subscription, _deserialize_subscription, _serialize_subscription
from ..common.subscription_invoice import SubscriptionInvoice, _deserialize_subscription_invoice, _serialize_subscription_invoice

@dataclass
class ChargeTestSubscriptionResponse:
    """테스트 구독 즉시 청구 성공 응답
    """
    subscription: Subscription
    """청구 뒤의 구독
    """
    invoice: SubscriptionInvoice
    """이번에 청구한 인보이스

    청구 일시는 그 회차의 원래 청구 예정 일시라 결제 일시보다 늦을 수 있습니다.
    """


def _serialize_charge_test_subscription_response(obj: ChargeTestSubscriptionResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["subscription"] = _serialize_subscription(obj.subscription)
    entity["invoice"] = _serialize_subscription_invoice(obj.invoice)
    return entity


def _deserialize_charge_test_subscription_response(obj: Any) -> ChargeTestSubscriptionResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "subscription" not in obj:
        raise KeyError("Missing required field 'subscription'")
    subscription = obj["subscription"]
    subscription = _deserialize_subscription(subscription)
    if "invoice" not in obj:
        raise KeyError("Missing required field 'invoice'")
    invoice = obj["invoice"]
    invoice = _deserialize_subscription_invoice(invoice)
    return ChargeTestSubscriptionResponse(subscription, invoice)
