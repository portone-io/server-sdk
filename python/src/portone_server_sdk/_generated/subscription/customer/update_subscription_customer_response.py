from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_customer import SubscriptionCustomer, _deserialize_subscription_customer, _serialize_subscription_customer

@dataclass
class UpdateSubscriptionCustomerResponse:
    """구독 고객 정보 수정 성공 응답
    """
    customer: SubscriptionCustomer
    """수정된 고객
    """


def _serialize_update_subscription_customer_response(obj: UpdateSubscriptionCustomerResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["customer"] = _serialize_subscription_customer(obj.customer)
    return entity


def _deserialize_update_subscription_customer_response(obj: Any) -> UpdateSubscriptionCustomerResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "customer" not in obj:
        raise KeyError("Missing required field 'customer'")
    customer = obj["customer"]
    customer = _deserialize_subscription_customer(customer)
    return UpdateSubscriptionCustomerResponse(customer)
