from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionCustomerHasNoBillingKeyError:
    """구독 고객에게 사용 가능한 빌링키가 없는 경우
    """
    message: Optional[str] = field(default=None)


def _serialize_subscription_customer_has_no_billing_key_error(obj: SubscriptionCustomerHasNoBillingKeyError) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    entity["type"] = "SUBSCRIPTION_CUSTOMER_HAS_NO_BILLING_KEY"
    if obj.message is not None:
        entity["message"] = obj.message
    return entity


def _deserialize_subscription_customer_has_no_billing_key_error(obj: Any) -> SubscriptionCustomerHasNoBillingKeyError:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "type" not in obj:
        raise KeyError("Missing required field 'type'")
    type = obj["type"]
    if type != "SUBSCRIPTION_CUSTOMER_HAS_NO_BILLING_KEY":
        raise ValueError("Expected 'SUBSCRIPTION_CUSTOMER_HAS_NO_BILLING_KEY' for type")
    if "message" in obj:
        message = obj["message"]
        if not isinstance(message, str):
            raise ValueError("Expected str for message")
    else:
        message = None
    return SubscriptionCustomerHasNoBillingKeyError(message)
