from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field
from ...subscription.customer.subscription_customer_bulk_failure import SubscriptionCustomerBulkFailure, _deserialize_subscription_customer_bulk_failure, _serialize_subscription_customer_bulk_failure

@dataclass
class SubscriptionCustomerDeleteItem:
    """구독 고객 한 건의 삭제 결과
    """
    customer_id: str
    """고객 아이디
    """
    deleted_at: Optional[str] = field(default=None)
    """삭제 시각

    삭제한 경우에만 있습니다. 이미 삭제된 고객이면 처음 삭제한 시각입니다.
    (RFC 3339 date-time)
    """
    failure: Optional[SubscriptionCustomerBulkFailure] = field(default=None)
    """삭제하지 못한 사유

    삭제하지 못한 경우에만 있습니다.
    """


def _serialize_subscription_customer_delete_item(obj: SubscriptionCustomerDeleteItem) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["customerId"] = obj.customer_id
    if obj.deleted_at is not None:
        entity["deletedAt"] = obj.deleted_at
    if obj.failure is not None:
        entity["failure"] = _serialize_subscription_customer_bulk_failure(obj.failure)
    return entity


def _deserialize_subscription_customer_delete_item(obj: Any) -> SubscriptionCustomerDeleteItem:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "customerId" not in obj:
        raise KeyError("Missing required field 'customerId'")
    customer_id = obj["customerId"]
    if not isinstance(customer_id, str):
        raise ValueError("Expected str for customer_id")
    if "deletedAt" in obj:
        deleted_at = obj["deletedAt"]
        if not isinstance(deleted_at, str):
            raise ValueError("Expected str for deleted_at")
    else:
        deleted_at = None
    if "failure" in obj:
        failure = obj["failure"]
        failure = _deserialize_subscription_customer_bulk_failure(failure)
    else:
        failure = None
    return SubscriptionCustomerDeleteItem(customer_id, deleted_at, failure)
