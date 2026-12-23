from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ..common.subscription import Subscription, _deserialize_subscription, _serialize_subscription
from ..common.subscription_invoice import SubscriptionInvoice, _deserialize_subscription_invoice, _serialize_subscription_invoice

@dataclass
class CreateSubscriptionResponse:
    """구독 생성 성공 응답
    """
    subscription: Subscription
    """생성된 구독
    """
    first_invoice: Optional[SubscriptionInvoice] = field(default=None)
    """첫 인보이스

    청구 시작일이 오늘이면 즉시 결제된 첫 인보이스가 함께 내려갑니다. 결제가 실패해도 요청은 성공하고 구독은 첫 회차 미수납 상태가 됩니다.
    """


def _serialize_create_subscription_response(obj: CreateSubscriptionResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["subscription"] = _serialize_subscription(obj.subscription)
    if obj.first_invoice is not None:
        entity["firstInvoice"] = _serialize_subscription_invoice(obj.first_invoice)
    return entity


def _deserialize_create_subscription_response(obj: Any) -> CreateSubscriptionResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "subscription" not in obj:
        raise KeyError("Missing required field 'subscription'")
    subscription = obj["subscription"]
    subscription = _deserialize_subscription(subscription)
    if "firstInvoice" in obj:
        first_invoice = obj["firstInvoice"]
        first_invoice = _deserialize_subscription_invoice(first_invoice)
    else:
        first_invoice = None
    return CreateSubscriptionResponse(subscription, first_invoice)
