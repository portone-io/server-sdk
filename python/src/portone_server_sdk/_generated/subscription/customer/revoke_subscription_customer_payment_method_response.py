from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_customer import SubscriptionCustomer, _deserialize_subscription_customer, _serialize_subscription_customer

@dataclass
class RevokeSubscriptionCustomerPaymentMethodResponse:
    """구독 고객 결제수단 해지 성공 응답
    """
    customer: SubscriptionCustomer
    """반영된 고객
    """


def _serialize_revoke_subscription_customer_payment_method_response(obj: RevokeSubscriptionCustomerPaymentMethodResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["customer"] = _serialize_subscription_customer(obj.customer)
    return entity


def _deserialize_revoke_subscription_customer_payment_method_response(obj: Any) -> RevokeSubscriptionCustomerPaymentMethodResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "customer" not in obj:
        raise KeyError("Missing required field 'customer'")
    customer = obj["customer"]
    customer = _deserialize_subscription_customer(customer)
    return RevokeSubscriptionCustomerPaymentMethodResponse(customer)
