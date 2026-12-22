from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionCustomerBulkFailureBillingKeyHasSchedules:
    """해지하려는 빌링키에 예약 결제가 걸려 있는 경우

    고객 삭제에서만 발생합니다. 고객은 삭제되지 않았고, 구독은 이미 해지되었습니다.
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_customer_bulk_failure_billing_key_has_schedules(obj: SubscriptionCustomerBulkFailureBillingKeyHasSchedules) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_BILLING_KEY_HAS_SCHEDULES"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_customer_bulk_failure_billing_key_has_schedules(obj: Any) -> SubscriptionCustomerBulkFailureBillingKeyHasSchedules:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_BILLING_KEY_HAS_SCHEDULES":
        raise ValueError("Expected 'SUBSCRIPTION_BILLING_KEY_HAS_SCHEDULES' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionCustomerBulkFailureBillingKeyHasSchedules(message)
