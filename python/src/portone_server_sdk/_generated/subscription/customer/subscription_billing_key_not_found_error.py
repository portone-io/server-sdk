from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionBillingKeyNotFoundError:
    """구독에 사용할 수 있는 빌링키가 아닌 경우
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_billing_key_not_found_error(obj: SubscriptionBillingKeyNotFoundError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_BILLING_KEY_NOT_FOUND"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_billing_key_not_found_error(obj: Any) -> SubscriptionBillingKeyNotFoundError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_BILLING_KEY_NOT_FOUND":
        raise ValueError("Expected 'SUBSCRIPTION_BILLING_KEY_NOT_FOUND' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionBillingKeyNotFoundError(message)
