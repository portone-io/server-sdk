from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionBillingKeyHasSchedulesError:
    """해지하려는 빌링키에 예약 결제가 걸려 있는 경우
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_billing_key_has_schedules_error(obj: SubscriptionBillingKeyHasSchedulesError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_BILLING_KEY_HAS_SCHEDULES"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_billing_key_has_schedules_error(obj: Any) -> SubscriptionBillingKeyHasSchedulesError:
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
    return SubscriptionBillingKeyHasSchedulesError(message)
