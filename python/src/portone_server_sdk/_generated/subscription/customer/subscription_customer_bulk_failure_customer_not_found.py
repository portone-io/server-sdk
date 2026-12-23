from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionCustomerBulkFailureCustomerNotFound:
    """구독 고객이 존재하지 않는 경우

    삭제된 고객도 여기에 해당합니다.
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_customer_bulk_failure_customer_not_found(obj: SubscriptionCustomerBulkFailureCustomerNotFound) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_CUSTOMER_NOT_FOUND"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_customer_bulk_failure_customer_not_found(obj: Any) -> SubscriptionCustomerBulkFailureCustomerNotFound:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_CUSTOMER_NOT_FOUND":
        raise ValueError("Expected 'SUBSCRIPTION_CUSTOMER_NOT_FOUND' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionCustomerBulkFailureCustomerNotFound(message)
