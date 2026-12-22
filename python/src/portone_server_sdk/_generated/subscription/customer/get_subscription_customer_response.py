from __future__ import annotations
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_customer import SubscriptionCustomer, _deserialize_subscription_customer, _serialize_subscription_customer

@dataclass
class GetSubscriptionCustomerResponse:
    """구독 고객 조회 성공 응답
    """
    customer: SubscriptionCustomer
    """조회된 고객
    """


def _serialize_get_subscription_customer_response(obj: GetSubscriptionCustomerResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["customer"] = _serialize_subscription_customer(obj.customer)
    return entity


def _deserialize_get_subscription_customer_response(obj: Any) -> GetSubscriptionCustomerResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "customer" not in obj:
        raise KeyError("Missing required field 'customer'")
    customer = obj["customer"]
    customer = _deserialize_subscription_customer(customer)
    return GetSubscriptionCustomerResponse(customer)
