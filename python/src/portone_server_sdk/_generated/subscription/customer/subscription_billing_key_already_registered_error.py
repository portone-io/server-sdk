from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionBillingKeyAlreadyRegisteredError:
    """다른 구독 고객이 이미 사용 중인 빌링키인 경우
    """
    customer_id: str
    """해당 빌링키를 사용 중인 고객 아이디
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_billing_key_already_registered_error(obj: SubscriptionBillingKeyAlreadyRegisteredError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_BILLING_KEY_ALREADY_REGISTERED"
    entity["customerId"] = obj.customer_id
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_billing_key_already_registered_error(obj: Any) -> SubscriptionBillingKeyAlreadyRegisteredError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_BILLING_KEY_ALREADY_REGISTERED":
        raise ValueError("Expected 'SUBSCRIPTION_BILLING_KEY_ALREADY_REGISTERED' for type")
    if "customerId" not in obj:
        raise KeyError("Missing required field 'customerId'")
    customer_id = obj["customerId"]
    if not isinstance(customer_id, str):
        raise ValueError("Expected str for customer_id")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionBillingKeyAlreadyRegisteredError(customer_id, message)
