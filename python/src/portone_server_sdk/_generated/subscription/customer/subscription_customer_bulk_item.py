from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...common.subscription_customer import SubscriptionCustomer, _deserialize_subscription_customer, _serialize_subscription_customer
from ...subscription.customer.subscription_customer_bulk_failure import SubscriptionCustomerBulkFailure, _deserialize_subscription_customer_bulk_failure, _serialize_subscription_customer_bulk_failure

@dataclass
class SubscriptionCustomerBulkItem:
    """구독 고객 한 건의 처리 결과
    """
    customer_id: str
    """고객 아이디
    """
    customer: Optional[SubscriptionCustomer] = field(default=None)
    """반영된 고객

    처리한 경우에만 있습니다.
    """
    failure: Optional[SubscriptionCustomerBulkFailure] = field(default=None)
    """처리하지 못한 사유

    처리하지 못한 경우에만 있습니다.
    """


def _serialize_subscription_customer_bulk_item(obj: SubscriptionCustomerBulkItem) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["customerId"] = obj.customer_id
    if obj.customer is not None:
        entity["customer"] = _serialize_subscription_customer(obj.customer)
    if obj.failure is not None:
        entity["failure"] = _serialize_subscription_customer_bulk_failure(obj.failure)
    return entity


def _deserialize_subscription_customer_bulk_item(obj: Any) -> SubscriptionCustomerBulkItem:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "customerId" not in obj:
        raise KeyError("Missing required field 'customerId'")
    customer_id = obj["customerId"]
    if not isinstance(customer_id, str):
        raise ValueError("Expected str for customer_id")
    if "customer" in obj:
        customer = obj["customer"]
        customer = _deserialize_subscription_customer(customer)
    else:
        customer = None
    if "failure" in obj:
        failure = obj["failure"]
        failure = _deserialize_subscription_customer_bulk_failure(failure)
    else:
        failure = None
    return SubscriptionCustomerBulkItem(customer_id, customer, failure)
