from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionCustomerEasyPayCharge:
    """충전식 포인트
    """
    pass
    """구독 고객 간편결제 수단
    """


def _serialize_subscription_customer_easy_pay_charge(obj: SubscriptionCustomerEasyPayCharge) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "CHARGE"
    return entity


def _deserialize_subscription_customer_easy_pay_charge(obj: Any) -> SubscriptionCustomerEasyPayCharge:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "CHARGE":
        raise ValueError("Expected 'CHARGE' for type")
    return SubscriptionCustomerEasyPayCharge()
