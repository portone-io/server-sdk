from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionCustomerBulkFailureInternal:
    """그 건을 처리하다 오류가 발생한 경우

    반영 여부는 고객을 다시 조회해 확인해야 합니다.
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_customer_bulk_failure_internal(obj: SubscriptionCustomerBulkFailureInternal) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "INTERNAL"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_customer_bulk_failure_internal(obj: Any) -> SubscriptionCustomerBulkFailureInternal:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "INTERNAL":
        raise ValueError("Expected 'INTERNAL' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionCustomerBulkFailureInternal(message)
