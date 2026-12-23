from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription import Subscription, _deserialize_subscription, _serialize_subscription
from ...common.subscription_customer import SubscriptionCustomer, _deserialize_subscription_customer, _serialize_subscription_customer

@dataclass
class CreateSubscriptionCustomerResponse:
    """구독 고객 등록 성공 응답
    """
    customer: SubscriptionCustomer
    """등록된 고객
    """
    subscription: Optional[Subscription] = field(default=None)
    """함께 만들어진 구독

    구독 정보를 함께 보낸 경우에만 존재합니다.
    """


def _serialize_create_subscription_customer_response(obj: CreateSubscriptionCustomerResponse) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["customer"] = _serialize_subscription_customer(obj.customer)
    if obj.subscription is not None:
        entity["subscription"] = _serialize_subscription(obj.subscription)
    return entity


def _deserialize_create_subscription_customer_response(obj: Any) -> CreateSubscriptionCustomerResponse:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "customer" not in obj:
        raise KeyError("Missing required field 'customer'")
    customer = obj["customer"]
    customer = _deserialize_subscription_customer(customer)
    if "subscription" in obj:
        subscription = obj["subscription"]
        subscription = _deserialize_subscription(subscription)
    else:
        subscription = None
    return CreateSubscriptionCustomerResponse(customer, subscription)
